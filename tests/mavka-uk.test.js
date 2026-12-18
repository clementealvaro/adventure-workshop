'use strict';
// CONTÉM SPOILERS: versão ucraniana da Mavka.
const test = require('node:test');
const assert = require('node:assert/strict');
const AW = require('../engine/aw.js');
const DEF = require('../adventures/mavka-preludio-uk/adventure.json');
const world = AW.compile(DEF);

const WALK = ['говорити з вербою', 'взяти гілку', 'північ', 'використати гілку з гніздом', 'взяти перо', 'дати перо куцю',
  'використати ножик з гілкою', 'на схід', 'взяти віник', 'іти на південь', 'підмести', 'взяти все', 'на північ',
  'дати тютюн водяникові', 'замісити борошно з водою', 'пд', 'розпалити піч кресалом', 'покласти тісто в піч', 'пн',
  'захід', 'захід', 'пд', 'дати свистунець потерчатам', 'пн', 'заграти на сопілці', 'говорити з лісовиком', 'сх',
  "зав'язати нитку", 'пн', 'говорити з перелесником', 'пн', 'покласти жайворонка в щілину', 'заграти на сопілочці'];

test('mavka uk: validador sem erros', () => {
  assert.deepEqual(AW.validate(DEF).filter(i => i.level === 'erro'), []);
});

test('mavka uk: caminho principal digitado em ucraniano chega à primavera', () => {
  let s = AW.newGame(world), ses = AW.newSession();
  for (const c of WALK) {
    const r = AW.step(world, s, ses, c);
    s = r.state; ses = r.session;
    assert.ok(r.result.ok || r.result.neutral || r.result.meta, `"${c}": ${r.result.text.join(' ')}`);
  }
  assert.equal(s.ending, 'primavera');
});

test('mavka uk: nenhum texto ficou em português', () => {
  const PT = /\b(você|não|está|para|com|uma|salgueiro|floresta)\b/i;
  const KEYS = new Set(['name', 'description', 'text', 'else', 'label', 'title']);
  const out = [];
  const walk = (x, k) => {
    if (typeof x === 'string') { if (KEYS.has(k)) out.push(x); return; }
    if (Array.isArray(x)) return x.forEach(y => walk(y, k));
    if (x && typeof x === 'object') for (const [kk, v] of Object.entries(x)) walk(v, KEYS.has(k) && /^\d+$/.test(kk) ? k : kk);
  };
  walk([DEF.locations, DEF.items, DEF.rules, DEF.endings, DEF.hints, DEF.intro]);
  for (const v of Object.values(DEF.messages)) if (typeof v === 'string') out.push(v);
  const all = out.join(' | ');
  const m = all.match(PT);
  assert.equal(m, null, m && all.slice(Math.max(0, m.index - 80), m.index + 40));
});

test('mavka uk: botões dão rótulos em ucraniano e frases que o parser resolve', () => {
  const s = AW.newGame(world);
  const c = AW.clickables(world, s);
  for (const x of c.here) {
    assert.match(x.label, /[\u0400-\u04ff]/);
    assert.equal(AW.parse(world, s, 'розглянути ' + x.phrase, AW.newSession()).object, x.id);
  }
  assert.equal(c.exits[0].label, 'північ');
});
