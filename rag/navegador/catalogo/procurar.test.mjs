// node --test rag/navegador/catalogo/procurar.test.mjs
import assert from "node:assert/strict";
import test from "node:test";

import { carregar, normalizar, procurar, termos } from "./procurar.mjs";

const TSV = [
  ["pt:dre:602073:por", "Lei n.º 7/2009, de 12 de fevereiro", "7/2009", "2009-02-12", "lei", "i", "https://diariodarepublica.pt/dr/detalhe/lei/7-2009-602073"],
  ["pt:dre:1:por", "Lei n.º 17/2009, de 6 de maio", "17/2009", "2009-05-06", "lei", "i", ""],
  ["pt:dre:2:por", "Decreto-Lei n.º 98-A/2026, de 3 de março", "98-A/2026", "2026-03-03", "decreto-lei", "i", ""],
  ["pt:dre:3:por", "Lei n.º 7/2009/A, de 1 de abril", "7/2009/A", "2009-04-01", "lei", "r", ""],
  ["pt:dre:4:por", "Portaria n.º 7/2009, de 2 de janeiro", "7/2009", "2009-01-02", "portaria", "r", ""],
  ["pt:dre:5:por", "Portaria n.º 70/2010, de 2 de janeiro", "70/2010", "2010-01-02", "portaria", "u", ""],
  ["pt:dre:6:por", "Lei n.º 99/2026, de 1 de dezembro", "99/2026", "2026-12-01", "lei", "i", "", "Altera a Lei n.º 7/2009, que aprova o Código do Trabalho"],
].map((c) => [...c.slice(0, 7), c[7] || "", normalizar(c[1] + " " + c[2]) + "#" + normalizar(c[7] || "")].join("\t")).join("\n");

test("normalizar tira acentos, «n.º» e pontuação", () => {
  assert.equal(normalizar("Decreto-Lei n.º 98-A/2026, de 3 de Março"), " decreto lei 98-a/2026 de 3 de marco ");
  assert.equal(normalizar("Lei nº 7/2009"), " lei 7/2009 ");
  assert.deepEqual(termos("Lei n.º 7/2009"), [" lei", " 7/2009 "]);
});

test("o número tem de aparecer inteiro", () => {
  const d = carregar(TSV);
  const r = procurar(d, "Lei n.º 7/2009");
  // a própria lei primeiro, e depois a que a altera (só no sumário), mesmo sendo mais recente
  assert.deepEqual(r.resultados.map((x) => x.id), ["pt:dre:602073:por", "pt:dre:6:por"]);
  assert.equal(procurar(d, "7/2009").total, 3);  // a lei, a portaria e a que altera; não a 17/2009 nem a 7/2009/A
  assert.deepEqual(procurar(d, "código trabalho").resultados.map((x) => x.sumario), ["Altera a Lei n.º 7/2009, que aprova o Código do Trabalho"]);
});

test("palavras pelo início, em qualquer ordem, e em vigor primeiro", () => {
  const d = carregar(TSV);
  assert.deepEqual(procurar(d, "decreto-lei 98-A/2026").resultados.map((x) => x.id), ["pt:dre:2:por"]);
  assert.deepEqual(procurar(d, "decreto lei março").resultados.map((x) => x.id), ["pt:dre:2:por"]);
  assert.deepEqual(procurar(d, "portaria janeiro").resultados.map((x) => x.id), ["pt:dre:5:por", "pt:dre:4:por"]);
  assert.equal(procurar(d, "port").total, 2);
  assert.equal(procurar(d, "ortaria").total, 0);
  assert.equal(procurar(d, "de do").total, 0);
});
