'use strict';
// CONTÉM SPOILERS da aventura Mavka · O Prelúdio.
const test = require('node:test');
const assert = require('node:assert/strict');
const AW = require('../engine/aw.js');
const DEF = require('../adventures/mavka-preludio/adventure.json');
const world = AW.compile(DEF);

function game() {
  let state = AW.newGame(world);
  let session = AW.newSession();
  const log = [];
  const g = {
    get state() { return state; },
    run(cmd) {
      const r = AW.step(world, state, session, cmd);
      state = r.state; session = r.session;
      log.push('> ' + cmd, ...(r.result.title ? [r.result.title.toUpperCase()] : []), ...r.result.text);
      return r.result;
    },
    text(cmd) { return g.run(cmd).text.join(' '); },
    log
  };
  return g;
}

const WALK = [
  'falar com salgueiro', 'pegar ramo', 'n', 'examinar ninho', 'falar com kuts', 'usar ramo com ninho', 'pegar pena',
  'dar pena para kuts', 'usar faquinha no ramo', 'l', 'falar com vodyanyk', 'pegar vassoura', 's', 'falar com zlydni',
  'usar vassoura', 'pegar tabaco', 'pegar passarinho', 'pegar farinha', 'pegar pederneira', 'n', 'dar tabaco ao vodyanyk',
  'usar farinha com rio', 's', 'usar pederneira com forno', 'usar massa no forno', 'n', 'o', 'o', 's',
  'falar com potercha', 'dar passarinho para potercha', 'n', 'examinar oco', 'tocar apito', 'falar com lisovyk', 'l',
  'amarrar fio', 'n', 'falar com perelesnyk', 'n', 'falar com sombra', 'colocar cotovia na fenda', 'soprar apito'
];

test('mavka: validador sem erros', () => {
  assert.deepEqual(AW.validate(DEF).filter(i => i.level === 'erro'), []);
});

test('mavka: caminho principal digitado chega à primavera', () => {
  const g = game();
  for (const c of WALK) {
    const r = g.run(c);
    assert.ok(r.ok || r.meta || r.neutral || r.ending, `"${c}" falhou: ${r.text.join(' ')}`);
  }
  assert.equal(g.state.ending, 'primavera');
  if (process.env.SHOW) console.log(g.log.join('\n'));
});

test('mavka: subir à Rocha sem o fio devolve à trilha', () => {
  const g = game();
  for (const c of WALK.slice(0, WALK.indexOf('amarrar fio'))) g.run(c);
  g.run('n');
  const r = g.run('n');
  assert.equal(r.ok, false);
  assert.equal(g.state.location, 'trilha');
  assert.match(r.text.join(' '), /esquece|não lembra/);
});

test('mavka: atalho do Perelesnyk só aparece depois da conversa e volta ao salgueiro', () => {
  const g = game();
  for (const c of WALK.slice(0, WALK.indexOf('amarrar fio'))) g.run(c);
  g.run('n');
  assert.ok(!AW.clickables(world, g.state).exits.some(x => x.dir === 'oeste'));
  g.run('falar com perelesnyk');
  const ex = AW.clickables(world, g.state).exits.find(x => x.dir === 'oeste');
  assert.equal(ex.label, 'atalho');
  g.run(ex.cmd);
  assert.equal(g.state.location, 'salgueiro');
});

test('mavka: apito na Rocha antes da cotovia não termina', () => {
  const g = game();
  for (const c of WALK.slice(0, WALK.indexOf('colocar cotovia na fenda'))) g.run(c);
  const r = g.run('usar apito');
  assert.equal(g.state.ending, null);
  assert.match(r.text.join(' '), /Falta/);
});

test('mavka: dicas sobem de nível e acompanham o progresso', () => {
  const g = game();
  const a = g.run('dica').text[0], b = g.run('dica').text[0], c = g.run('dica').text[0], d = g.run('dica').text[0];
  assert.notEqual(a, b); assert.notEqual(b, c); assert.equal(c, d);
  assert.match(c, /FALAR COM SALGUEIRO/);
  g.run('falar com salgueiro');
  assert.match(g.run('dica').text[0], /diabinho/);
  // dica não muda estado
  const before = JSON.stringify(g.state);
  g.run('dica');
  assert.equal(JSON.stringify(g.state), before);
});

test('mavka: toda frase de botão resolve para o próprio item ao longo do caminho', () => {
  const g = game();
  for (const c of WALK) {
    const s = g.state;
    const cl = AW.clickables(world, s);
    for (const x of cl.here.concat(cl.held)) {
      const p = AW.parse(world, s, 'examinar ' + x.phrase, AW.newSession());
      assert.equal(p.object, x.id, `${x.phrase} em ${s.location}`);
    }
    g.run(c);
  }
});

test('mavka: dar coisa errada não gasta nada', () => {
  const g = game();
  for (const c of WALK.slice(0, WALK.indexOf('dar tabaco ao vodyanyk'))) g.run(c);
  const before = JSON.stringify(g.state.items);
  g.run('dar farinha para vodyanyk');
  assert.equal(JSON.stringify(g.state.items), before);
});
