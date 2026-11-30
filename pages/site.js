// Comum a todas as páginas do site.

// Quem visita a partir do Windows vê primeiro o botão do Windows (só na página inicial).
const caixa = document.getElementById("descarga");
if (caixa && /Windows/i.test(navigator.userAgent)) {
  const win = document.getElementById("windows"), mac = document.getElementById("mac");
  caixa.insertBefore(win, mac);
  win.classList.remove("segundo");
  mac.classList.add("segundo");
}

// Modo claro / escuro: o botão troca e guarda a escolha.
const botaoTema = document.getElementById("tema");
const escuroAgora = () => (document.documentElement.dataset.tema || (matchMedia("(prefers-color-scheme: dark)").matches ? "escuro" : "claro")) === "escuro";
function mostrarTema() {
  const escuro = escuroAgora();
  botaoTema.setAttribute("aria-pressed", String(escuro));
  botaoTema.querySelector("span").textContent = escuro ? "Modo claro" : "Modo escuro";
}
if (botaoTema) {
  botaoTema.addEventListener("click", () => {
    const novo = escuroAgora() ? "claro" : "escuro";
    document.documentElement.dataset.tema = novo;
    try { localStorage.setItem("tema", novo); } catch (e) {}
    mostrarTema();
  });
  mostrarTema();
}

// A mesma norma em duas datas (só na página inicial).
document.querySelectorAll("[data-data]").forEach((b) =>
  b.addEventListener("click", () => {
    document.querySelectorAll("[data-data]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    document.querySelectorAll("[data-versao]").forEach((p) => (p.hidden = p.dataset.versao !== b.dataset.data));
  })
);
