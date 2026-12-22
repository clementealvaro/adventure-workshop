'use strict';
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');
const AW = require('../engine/aw.js');

const DIR = path.join(__dirname, '..', 'adventures', 'minha-pitashka');
const read = f => JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8'));
const PT = read('adventure.json');
const UK = read('adventure.uk.json');

// Caminho completo só com toques: [verbo, objeto, com].
const f = id => ['fazer', id];
const PATH = [
  f('comecar'), ['maritaca', 'fenda'], ['maritaca', 'coquinho'], f('voar-norte'), f('voar-sul'), f('voar-longe'), f('partir'), f('pagina-1'),
  ['leleka', 'galho-ninho'], f('voar-embora'), f('pagina-2'), ['leleka', 'trouxinha-longe'], f('seguir'),
  ['maritaca', 'ela'], ['leleka', 'ele'], f('entrar'), ['usar', 'w-walk', 'w-you'], ['usar', 'w-cold', 'w-yes'], f('sair-noite'),
  f('mais-volta'), f('mais-volta'), f('mais-volta'), f('mais-volta'), ['juntos', 'tranca'], f('pagina-3'),
  ['leleka', 'lelekas'], f('cozinhar'), ['maritaca', 'ingredientes'], ['leleka', 'panela'], ['maritaca', 'forno'], ['juntos', 'mesa'],
  ['maritaca', 'janela'], ['juntos', 'janela'], f('dia-seguinte'), ['maritaca', 'pelmeni'], ['usar', 'p-ruim', 'p-poc'],
  ['leleka', 'trouxinha'], ['maritaca', 'trouxinha'], f('responder'), f('subir'),
  ['leleka', 'musica'], ['maritaca', 'musica'], f('combinar'), f('pagina-7'), ['leleka', 'p-opa'], f('entrar-quintal'),
  f('ouvir-velho'), f('ir-arvore'), ['leleka', 'fenda'], f('voltar-festa'), ['juntos', 'argolas'], f('pagina-9'), f('olhar-fim'),
  f('por-galho'), f('por-fio'), f('por-argolas'), f('por-dicionario'), f('plantar'), f('sentar'), f('ficar')
];
const intent = ([verb, object, w]) => ({ kind: 'intent', verb, object: object || null, with: w || null });

function walk(world, each, said) {
  let s = AW.newGame(world), ses = AW.newSession();
  for (const step of PATH) {
    if (each) each(s, step);
    const r = AW.stepIntent(world, s, ses, intent(step));
    assert.ok(r.result.ok, `${step.join(' ')}: ${r.result.text}`);
    if (said) said.push(...r.result.text);
    s = r.state; ses = r.session;
  }
  return s;
}

test('pitashka: as duas versões são válidas e têm o mesmo mundo', () => {
  for (const d of [PT, UK]) assert.deepStrictEqual(AW.validate(d).filter(i => i.level === 'erro'), []);
  assert.deepStrictEqual(AW.compareLanguages(PT, UK), []);
});

test('pitashka: o caminho completo termina igual nas duas línguas', () => {
  const a = walk(AW.compile(PT)), b = walk(AW.compile(UK));
  assert.strictEqual(a.ending, 'ninho-novo');
  assert.deepStrictEqual(a, b);
});

test('pitashka: cada passo do caminho está nos botões da tela', () => {
  const w = AW.compile(PT);
  walk(w, (s, step) => {
    const list = AW.padIntents(w, s).map(i => [i.verb, i.object, i.with].join());
    const [v, a, b] = step;
    assert.ok(list.includes([v, a, b || null].join()) || list.includes([v, b, a].join()), step.join(' '));
  });
});

test('pitashka: trocar de língua a cada passo não muda a partida', () => {
  const w = [AW.compile(PT), AW.compile(UK)];
  let s = AW.newGame(w[0]), n = 0;
  for (const step of PATH) {
    const world = w[n++ % 2];
    const saved = AW.load(world, AW.serialize(w[n % 2], s));
    assert.ok(saved.ok, saved.error);
    s = AW.stepIntent(world, saved.state, AW.newSession(), intent(step)).state;
  }
  assert.strictEqual(s.ending, 'ninho-novo');
});

test('pitashka: sempre há dica enquanto houver o que fazer', () => {
  const w = AW.compile(PT);
  walk(w, (s, step) => {
    if (['capa', 'creditos', 'montanha'].includes(s.location)) return;
    const r = AW.stepIntent(w, s, AW.newSession(), { kind: 'intent', verb: 'dica' });
    assert.ok(r.result.hint === 0, `${s.location} antes de ${step.join(' ')}`);
  });
});

test('pitashka: sozinho ele não abre o portão nem canta, e ela não desata o nó', () => {
  const w = AW.compile(PT);
  walk(w, (s, step) => {
    const fails = i => { const r = AW.execute(w, s, intent(i)); assert.deepStrictEqual(r.state.flags, s.flags, i.join(' ')); };
    if (step[1] === 'tranca') { fails(['maritaca', 'tranca']); fails(['leleka', 'tranca']); }
    if (step.join() === 'leleka,musica') { fails(['maritaca', 'musica']); fails(['juntos', 'musica']); }
    if (step.join() === 'leleka,trouxinha') fails(['maritaca', 'trouxinha']);
    if (step.join() === 'leleka,p-opa') { fails(['maritaca', 'p-opa']); fails(['juntos', 'p-opa']); }
    if (step.join() === 'leleka,fenda') { fails(['maritaca', 'fenda']); fails(['juntos', 'fenda']); }
  });
});

const strings = (x, k, out = []) => {
  if (typeof x === 'string') out.push([k, x]);
  else if (Array.isArray(x)) x.forEach(v => strings(v, k, out));
  else if (x && typeof x === 'object') for (const [kk, v] of Object.entries(x)) strings(v, kk, out);
  return out;
};
const texts = d => strings({ locations: d.locations, items: d.items, rules: d.rules, endings: d.endings, hints: d.hints, messages: d.messages })
  .filter(([k]) => ['name', 'label', 'description', 'text', 'else', 'title'].includes(k) || /^[a-z]+[A-Z]/.test(k)).map(x => x[1]);

test('pitashka: a versão ucraniana não tem português nem letra russa', () => {
  const said = [];
  walk(AW.compile(UK), null, said);
  for (const s of texts(UK).concat(said)) {
    assert.doesNotMatch(s, /[ыэъё]/i, s);
    const latin = s.replace(/\b(YOU|COLD|WALK|YES|HELLO|Yes, cold|Opa, bão|Bão|RUIM|OPA, BÃO|ruim)\b/gi, '').match(/[a-zà-ú]{2,}/gi);
    assert.strictEqual(latin, null, s);
  }
});

test('pitashka: o que não pode aparecer não aparece', () => {
  const pt = texts(PT).join('\n'), uk = texts(UK).join('\n');
  assert.doesNotMatch(pt, /\b(guerra|soldados?|invas\w+|FIM|alianças?)\b/);
  assert.doesNotMatch(uk, /(війн|Війн|солдат|окуп|КІНЕЦЬ|обручк)/);
  // O segredo do nome só existe em ucraniano.
  assert.doesNotMatch(pt, /ptashka|пташка/i);
  assert.match(uk, /пташка/);
});
