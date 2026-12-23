'use strict';
// CONTÉM SPOILERS da aventura Nada à Vista.
const test = require('node:test');
const assert = require('node:assert/strict');
const AW = require('../engine/aw.js');
const DEF = require('../adventures/nada-a-vista/adventure.json');
const world = AW.compile(DEF);

function game(cmds) {
  let state = AW.newGame(world);
  let session = AW.newSession();
  const g = {
    get state() { return state; },
    run(cmd) { const r = AW.step(world, state, session, cmd); state = r.state; session = r.session; return r.result; },
    text(cmd) { return this.run(cmd).text.join(' '); }
  };
  for (const c of cmds || []) g.run(c);
  return g;
}
const WALK = [
  'usar mao na tomada', 'usar mao no cinto', 'ler manual', 'pegar manual', 'pegar colete', 'oeste', 'abrir gaveta', 'examinar foto', 'usar foto',
  'pegar bandeja', 'pegar panela', 'pegar caneca', 'usar mao na bandeja', 'descer', 'usar bandeja no rasgo', 'subir', 'abrir cafeteira',
  'descer', 'usar fusivel na bomba', 'subir', 'leste', 'subir', 'usar caneca no mar', 'entrar', 'oeste', 'descer',
  'usar caneca no analisador', 'usar cartucho na branquia', 'subir', 'leste', 'subir', 'descer', 'norte', 'usar cartao no olho',
  'usar olho', 'leste', 'usar panela no caranguejo', 'usar colete na celula', 'oeste', 'sul', 'subir', 'pegar celula', 'entrar',
  'oeste', 'descer', 'usar celula no motor', 'subir', 'leste', 'examinar painel', 'subir', 'descer', 'descer', 'usar olho',
  'usar caderno', 'usar pele no gelo', 'entrar', 'usar manta', 'virar quadro', 'ligar abajur', 'descer', 'examinar caixa',
  'usar cabo na caixa', 'falar com voz', 'entrar', 'usar nucleo no painel', 'subir', 'jogar bola no mar', 'encher caneca com mar', 'entrar', 'usar manche'
];
const upTo = cmd => WALK.slice(0, WALK.indexOf(cmd));

test('bia: validador sem erros e sem texto vazio', () => {
  assert.deepEqual(AW.validate(DEF).filter(i => i.level === 'erro'), []);
  for (const r of DEF.rules) for (const t of [r.text, r.else]) {
    for (const v of Array.isArray(t) ? t : [{ text: t }]) if (v.text != null) assert.ok(v.text.length > 3, r.id);
  }
});

test('bia: caminho principal digitado chega ao final', () => {
  const g = game();
  for (const c of WALK) {
    const r = g.run(c);
    assert.ok(r.ok || r.meta || r.neutral || r.ending, `"${c}" falhou: ${r.text.join(' ')}`);
  }
  assert.equal(g.state.ending, 'ja-tem-gente');
});

test('bia: presa no cinto até carregar a mão', () => {
  const g = game();
  assert.match(g.text('subir'), /cinto me devolve/);
  assert.match(g.text('usar mao no cinto'), /0%/);
  g.run('ligar mao na tomada'); g.run('abrir cinto com mao');
  assert.ok(g.run('subir').ok);
});

test('bia: bandeja sem ímã não segura, bomba espera o rasgo', () => {
  const g = game(upTo('usar mao na bandeja').concat(['descer']));
  assert.equal(g.run('usar bandeja no rasgo').ok, false);
  g.run('subir'); g.run('abrir cafeteira'); g.run('descer');
  assert.match(g.text('usar fusivel na bomba'), /Primeiro o rasgo/);
  assert.equal(g.state.items.fusivel, '@inventario');
});

test('bia: a voz do mar nunca diz "chefe"; a SALDANHA de verdade diz', () => {
  // A pista principal. Vale para tudo o que é dito antes da verdade.
  const g = game();
  for (const c of WALK) {
    if (c === 'usar cabo na caixa') break;
    for (const cmd of [c, 'falar com saldanha', 'dica', 'dica', 'dica']) assert.doesNotMatch(g.text(cmd), /chefe|senhora/i, cmd);
  }
  assert.match(g.text('usar cabo na caixa'), /Chefe\?.*Com quem a senhora estava falando\?/s);
  assert.match(g.text('falar com caixa'), /chefe|senhora/i);
});

test('bia: nada pode ser largado', () => {
  const g = game(upTo('usar mao na bandeja'));
  for (const i of ['colete', 'caneca', 'bola', 'panela']) { assert.equal(g.run('largar ' + i).ok, false); assert.equal(g.state.items[i], '@inventario'); }
});

test('bia: o mar só faz as pazes com a SALDANHA instalada, e a nave só sai com a caneca', () => {
  const g = game(WALK.slice(0, WALK.indexOf('usar nucleo no painel') - 1));
  assert.equal(g.state.location, 'casco');
  assert.equal(g.run('usar bola no mar').ok, false);
  assert.match(g.text('usar caneca no mar'), /foge/);
  assert.match(g.text('descer'), /empurra/);
  for (const c of ['entrar', 'usar nucleo no painel', 'subir', 'usar bola no mar', 'entrar']) assert.ok(g.run(c).ok, c);
  assert.match(g.text('usar manche'), /Falta alguém/);
  assert.equal(g.state.ending, null);
});

test('bia: em todo ponto do caminho existe uma dica em três níveis', () => {
  for (const h of DEF.hints) assert.equal(h.text.length, 3, h.id);
  const g = game();
  for (const c of WALK.slice(0, -1)) { g.run(c); assert.notEqual(g.text('dica'), world.messages.noHint, c); }
});
