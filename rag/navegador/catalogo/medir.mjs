// Mede a pesquisa de diplomas do catálogo em JavaScript (Node, o mesmo motor V8 do Chrome).
//   node --expose-gc rag/navegador/catalogo/medir.mjs [dados/catalogo.tsv.gz] [n]
// A memória é a do catálogo preparado: o heap do V8 depois de recolher o lixo, e o RSS do processo (inclui o texto
// descomprimido), sem a página.
// - carregar: descomprimir e preparar o catálogo (uma vez por visita);
// - «número»: n diplomas portugueses ao acaso (semente fixa), procurados pelo título até ao número
//   («Lei n.º 7/2009»); conta-se se o diploma vem nos 10 primeiros;
// - «palavras»: n consultas de duas palavras (5 letras ou mais) tiradas de títulos ao acaso; só o tempo.
import { readFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

import { carregar, diploma, procurar } from "./procurar.mjs";

const aqui = dirname(fileURLToPath(import.meta.url));
const ficheiro = process.argv[2] || join(aqui, "dados", "catalogo.tsv.gz");
const n = Number(process.argv[3] || 300);

let semente = 20261201;
const acaso = () => ((semente = (semente * 1103515245 + 12345) % 2147483648) / 2147483648);
const resumo = (v) => {
  const o = [...v].sort((a, b) => a - b);
  return { n: o.length, mediana: +o[Math.floor(o.length / 2)].toFixed(1), p90: +o[Math.floor(0.9 * (o.length - 1))].toFixed(1), maximo: +o[o.length - 1].toFixed(1) };
};

const comprimido = readFileSync(ficheiro);
const memoria0 = process.memoryUsage().heapUsed, rss0 = process.memoryUsage().rss;
let t = performance.now();
const tsv = gunzipSync(comprimido).toString("utf-8");
const descomprimir = performance.now() - t;
t = performance.now();
const catalogo = carregar(tsv);
const preparar = performance.now() - t;
globalThis.gc?.();
const memoria = (process.memoryUsage().heapUsed - memoria0) / 1e6, rss = (process.memoryUsage().rss - rss0) / 1e6;

const todos = catalogo.linhas.map(diploma);
const comNumero = todos.filter((d) => d.id.startsWith("pt:") && d.numero && d.titulo.includes(d.numero));
const tempos = [], palavras = [];
let certos = 0;
for (let i = 0; i < n; i++) {
  const d = comNumero[Math.floor(acaso() * comNumero.length)];
  const consulta = d.titulo.slice(0, d.titulo.indexOf(d.numero) + d.numero.length);
  t = performance.now();
  const r = procurar(catalogo, consulta, 10);
  tempos.push(performance.now() - t);
  if (r.resultados.some((x) => x.id === d.id)) certos++;
}
for (let i = 0; i < n; i++) {
  const ps = todos[Math.floor(acaso() * todos.length)].titulo.split(/\s+/).filter((p) => p.length >= 5);
  const consulta = ps.length >= 2 ? ps[0] + " " + ps[ps.length - 1] : ps[0] || "lei";
  t = performance.now();
  procurar(catalogo, consulta, 20);
  palavras.push(performance.now() - t);
}

console.log(JSON.stringify({
  diplomas: catalogo.length, comprimido_mb: +(comprimido.length / 1e6).toFixed(2), descomprimido_mb: +(Buffer.byteLength(tsv) / 1e6).toFixed(1),
  descomprimir_ms: +descomprimir.toFixed(0), preparar_ms: +preparar.toFixed(0), memoria_heap_mb: +memoria.toFixed(0), memoria_rss_mb: +rss.toFixed(0),
  numero: { ...resumo(tempos), nos_10_primeiros: certos, unidade: "ms" }, palavras: { ...resumo(palavras), unidade: "ms" },
  node: process.version, data: new Date().toISOString().slice(0, 16),
}, null, 1));
