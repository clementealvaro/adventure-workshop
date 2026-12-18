'use strict';
// CONTÉM SPOILERS da aventura Ilha Camaleão · Destinatário Desconhecido.
const test = require('node:test');
const assert = require('node:assert/strict');
const AW = require('../engine/aw.js');
const DEF = require('../adventures/ilha-camaleao/adventure.json');
const world = AW.compile(DEF);

function game() {
  let state = AW.newGame(world);
  let session = AW.newSession();
  return {
    get state() { return state; },
    run(cmd) { const r = AW.step(world, state, session, cmd); state = r.state; session = r.session; return r.result; },
    text(cmd) { return this.run(cmd).text.join(' '); }
  };
}
const play = (g, cmds) => { for (const c of cmds) g.run(c); };

const WALK = [
  'pegar helice', 'usar helice com asa', 'abrir malote', 'pegar charque', 'n', 'l', 'falar com faroleiro',
  'usar carta com porta', 'falar com bene', 'falar com bene', 'falar com bene', 'pegar aviso', 'abrir encomenda',
  'usar cachaca com almofada', 'carimbar aviso', 'o', 'n', 'dar charque ao cachorro', 'pegar uniforme', 'vestir farda',
  'mostrar passe ao guarda', 'n', 'o', 'pegar pedra', 'pegar telegrama', 'cortar telegrama', 'l', 'l', 'descer',
  'girar pedra', 'girar pedra', 'girar pedra', 'entrar', 'colocar pedra no altar', 'sair', 'entregar telegrama a vogt',
  'entrar', 'usar malote na esfera'
];
const upTo = cmd => WALK.slice(0, WALK.indexOf(cmd));

test('ilha: validador sem erros', () => {
  assert.deepEqual(AW.validate(DEF).filter(i => i.level === 'erro'), []);
});

test('ilha: caminho principal digitado chega ao final', () => {
  const g = game();
  for (const c of WALK) {
    const r = g.run(c);
    assert.ok(r.ok || r.meta || r.neutral || r.ending, `"${c}" falhou: ${r.text.join(' ')}`);
  }
  assert.equal(g.state.ending, 'destinatario-desconhecido');
});

test('ilha: malote não sai sem alavanca', () => {
  const g = game();
  assert.equal(g.run('pegar malote').ok, false);
  assert.match(g.text('empurrar asa'), /alavanca/);
});

test('ilha: o faroleiro só abre com a carta', () => {
  const g = game();
  play(g, upTo('usar carta com porta'));
  assert.equal(g.run('dar encomenda ao faroleiro').ok, false);
  assert.match(g.text('bater na porta'), /cadê a minha carta/);
  assert.ok(g.run('passar carta por baixo da porta').ok || g.run('dar carta ao faroleiro').ok);
  assert.equal(g.state.flags['farol-aberto'], true);
});

test('ilha: carimbo seco não serve, aviso sem carimbo é recusado', () => {
  const g = game();
  play(g, upTo('usar cachaca com almofada'));
  assert.match(g.text('usar carimbo com aviso'), /seca/);
  play(g, ['o', 'n', 'dar charque ao cachorro', 'pegar uniforme', 'vestir uniforme']);
  assert.match(g.text('dar aviso ao guarda'), /Kein Stempel/);
  assert.equal(g.state.flags['portao-aberto'], false);
});

test('ilha: sem farda o guarda grita, com farda e sem papel pede papel', () => {
  const g = game();
  play(g, upTo('o').concat(['o', 'n']));
  assert.match(g.text('n'), /HALT/);
  play(g, ['dar charque ao cachorro', 'pegar uniforme', 'usar uniforme']);
  assert.match(g.text('n'), /Papiere/);
  assert.equal(g.state.location, 'enseada');
});

test('ilha: cachorro guarda o uniforme até comer', () => {
  const g = game();
  play(g, ['pegar charque', 'n', 'n']);
  assert.equal(g.run('pegar uniforme').ok, false);
  g.run('jogar charque para o cachorro');
  assert.ok(g.run('pegar uniforme').ok);
});

test('ilha: a pedra gêmea abre a porta à distância, e à mão o disco não gira', () => {
  const g = game();
  play(g, upTo('girar pedra'));
  assert.equal(g.run('girar disco').ok, false);
  play(g, ['subir', 'o']);
  play(g, ['girar pedra', 'girar pedra', 'girar pedra']);
  assert.equal(g.state.flags['porta-aberta'], true);
  play(g, ['l', 'l', 'descer']);
  assert.ok(g.run('entrar').ok);
  assert.equal(g.state.location, 'camara');
});

test('ilha: telegrama inteiro e telegrama antes da hora não fazem Vogt saltar', () => {
  const g = game();
  const w = WALK.filter(c => c !== 'cortar telegrama');
  play(g, w.slice(0, w.indexOf('entregar telegrama a vogt')));
  assert.match(g.text('dar telegrama ao vogt'), /NICHT GENEHMIGT/);
  assert.equal(g.state.flags['vogt-no-sino'], false);
  const h = game();
  play(h, upTo('girar pedra'));
  assert.match(h.text('dar telegrama ao vogt'), /Später/);
  assert.equal(h.state.items.telegrama, '@inventario');
});

test('ilha: a esfera dá choque na mão nua e o Vogt impede antes do salto', () => {
  const g = game();
  play(g, upTo('sair'));
  assert.match(g.text('usar malote com esfera'), /FINGER WEG/);
  play(g, ['sair', 'dar telegrama ao vogt', 'entrar']);
  assert.match(g.text('pegar esfera'), /choque/);
  assert.equal(g.state.ending, null);
  g.run('pegar esfera com malote');
  assert.equal(g.state.ending, 'destinatario-desconhecido');
});

test('ilha: cachaça também vem do Seu Bené', () => {
  const g = game();
  play(g, upTo('abrir encomenda'));
  assert.ok(g.run('dar encomenda ao bene').ok);
  assert.equal(g.state.items.cachaca, '@inventario');
});
