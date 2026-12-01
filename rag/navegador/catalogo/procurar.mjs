// Pesquisa de diplomas por título, número e sumário, toda no browser (protótipo de 01/12/2026, não publicado).
// O catálogo (`construir.py`) descarrega-se uma vez; a pesquisa não sai do browser.
// Cada palavra da consulta tem de começar uma palavra do título ou do número; um número («7/2009») tem de
// aparecer inteiro. Ordem: primeiro os que têm as palavras todas no título ou no número (e não só no sumário);
// depois, em vigor primeiro, o estado desconhecido, os revogados; dentro de cada um, o mais recente primeiro.
//
// O catálogo fica em memória como as linhas em bruto e a chave já normalizada pelo `construir.py`; os campos
// de um diploma só se separam quando ele entra nos resultados.

const VAZIAS = new Set(["de", "do", "da", "dos", "das", "e", "o", "a", "n", "no", "na"]);
const PESO_ESTADO = { i: 2, p: 2, u: 1, n: 0, r: 0 };
const NO_TITULO = 300000000; // acima de qualquer estado e data em `ordem`

// Igual a `normalizar` de `construir.py` (há um teste que compara as duas).
export function normalizar(texto) {
  return " " + texto
    .replace(/\n/g, " ")
    .normalize("NFD").replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/\bn\.? *[º°o]\.? *(?=\d)/g, " ")
    .replace(/(?<![0-9])-/g, " ") // «decreto-lei» como «decreto lei»; «98-A/2026» fica inteiro
    .replace(/[^a-z0-9/\-]+/g, " ")
    .replace(/ +/g, " ")
    .trim() + " ";
}

export function carregar(tsv) {
  const linhas = tsv.split("\n");
  const chaves = new Array(linhas.length);
  const ordem = new Int32Array(linhas.length); // estado e data num número: maior vem primeiro
  for (let i = 0; i < linhas.length; i++) {
    const l = linhas[i];
    const fim = l.lastIndexOf("\t");
    chaves[i] = l.slice(fim + 1);
    const c = l.slice(0, fim).split("\t", 6);
    ordem[i] = (PESO_ESTADO[c[5]] ?? 1) * 100000000 + (Number((c[3] || "").replace(/-/g, "")) || 0);
  }
  return { linhas, chaves, ordem, length: linhas.length };
}

export function diploma(linha) {
  const [id, titulo, numero, data, tipo, estado, url, sumario] = linha.split("\t");
  return { id, titulo, numero, data, tipo, estado, url, sumario };
}

export function termos(consulta) {
  return normalizar(consulta).trim().split(" ").filter((t) => t && !VAZIAS.has(t))
    .map((t) => (/\d/.test(t) ? " " + t + " " : " " + t));
}

export function procurar(catalogo, consulta, limite = 20) {
  const ts = termos(consulta);
  if (!ts.length) return { total: 0, resultados: [] };
  const { chaves, ordem } = catalogo;
  const melhores = []; // [nota, índice] dos `limite` primeiros, já por ordem: não se ordenam os milhares que passam
  let total = 0;
  for (let i = 0; i < chaves.length; i++) {
    const chave = chaves[i];
    const corte = chave.indexOf("#");
    let ok = true, titulo = true;
    for (const t of ts) {
      const p = chave.indexOf(t);
      if (p < 0) { ok = false; break; }
      if (corte >= 0 && p > corte) titulo = false;
    }
    if (!ok) continue;
    total++;
    const o = ordem[i] + (titulo ? NO_TITULO : 0);
    if (melhores.length === limite && o <= melhores[limite - 1][0]) continue;
    let j = melhores.length;
    while (j > 0 && o > melhores[j - 1][0]) j--;
    melhores.splice(j, 0, [o, i]);
    if (melhores.length > limite) melhores.pop();
  }
  return { total, resultados: melhores.map(([, i]) => diploma(catalogo.linhas[i])) };
}
