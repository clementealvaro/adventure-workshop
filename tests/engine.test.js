'use strict';
// npm test
const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('path');
const AW = require('../engine/aw.js');
const DEF = require('../adventures/teste-m0/adventure.json');

const world = AW.compile(DEF);

function game() {
  let state = AW.newGame(world);
  let session = AW.newSession();
  const g = {
    get state() { return state; },
    run(cmd) {
      const r = AW.step(world, state, session, cmd);
      state = r.state; session = r.session;
      return r.result;
    },
    text(cmd) { return g.run(cmd).text.join(' '); },
    where(item) { return state.items[item]; }
  };
  return g;
}

function cloneDef() { return JSON.parse(JSON.stringify(DEF)); }

// ------------------------------------------------------------- nível 1

test('microaventura passa no validador sem erros', () => {
  const errs = AW.validate(DEF).filter(i => i.level === 'erro');
  assert.deepEqual(errs, []);
});

test('validador pega referências quebradas', () => {
  const d = cloneDef();
  d.locations.deposito.exits.norte.to = 'lugar-nenhum';
  d.rules[0].do.push({ set: { 'flag-fantasma': true } });
  d.items.caixa.at = 'sotao';
  const msgs = AW.validate(d).filter(i => i.level === 'erro').map(i => i.msg).join(' | ');
  assert.match(msgs, /destino inexistente "lugar-nenhum"/);
  assert.match(msgs, /flag não declarada "flag-fantasma"/);
  assert.match(msgs, /lugar inexistente "sotao"/);
});

test('validador exige arte exclusiva no final', () => {
  const d = cloneDef();
  d.endings.liberdade.art = 'patio';
  assert.ok(AW.validate(d).some(i => i.level === 'erro' && /mesma de um local/.test(i.msg)));
  delete d.endings.liberdade.art;
  assert.ok(AW.validate(d).some(i => i.level === 'erro' && /arte própria/.test(i.msg)));
});

test('validador recusa IDs repetidos entre tipos', () => {
  const d = cloneDef();
  d.items.patio = { name: 'x', nouns: ['x'], at: 'deposito' };
  assert.ok(AW.validate(d).some(i => /id repetido/.test(i.msg)));
});

test('busca exaustiva: final alcançável, zero softlock, zero violação', () => {
  const r = AW.explore(world);
  assert.equal(r.truncated, false);
  assert.deepEqual(r.missingEndings, []);
  assert.equal(r.softlocks.length, 0);
  assert.deepEqual(r.violations, []);
});

test('busca exaustiva detecta softlock plantado', () => {
  const d = cloneDef();
  // Sabotagem: o pé de cabra pode ser quebrado à toa, e sem ele a porta nunca abre.
  d.rules.unshift({ id: 'sabotagem', verb: ['quebrar'], object: 'pe-de-cabra', text: 'Crac.', do: [{ consume: 'pe-de-cabra' }] });
  const r = AW.explore(AW.compile(d));
  assert.ok(r.softlocks.length > 0);
});

// ------------------------------------------------------------- parser

test('normalização: caixa, acentos, pontuação', () => {
  assert.equal(AW.normalize('  Pegar a CHAVE, já!  '), 'pegar a chave ja');
  assert.equal(AW.normalize('Pé-de-cabra'), 'pe de cabra');
});

test('verbos: sinônimos, imperativo, 1ª pessoa, sem acento', () => {
  for (const cmd of ['abrir caixa', 'abre a caixa', 'Abra a caixa!', 'abro caixa', 'destrancar a caixa']) {
    const g = game();
    assert.match(g.text(cmd), /abre a caixa/, cmd);
  }
  for (const cmd of ['examinar porta', 'x porta', 'olhar a porta', 'olhe para a porta', 'inspeciona porta', 'ver porta']) {
    assert.match(game().text(cmd), /Madeira grossa/, cmd);
  }
});

test('direções: abreviação, por extenso, com verbo, por apelido', () => {
  const ok = ['n', 'norte', 'ir norte', 'vai pro norte', 'ir para o norte', 'siga ao norte', 'ir para a porta', 'entrar na porta'];
  for (const cmd of ok) {
    const g = game();
    g.run('abrir caixa'); g.run('pegar pe de cabra'); g.run('usar pe de cabra na porta');
    const r = g.run(cmd);
    assert.equal(g.state.location, 'patio', cmd + ' => ' + r.text.join(' '));
  }
});

test('"usar X em Y" e "abrir Y com X" são a mesma coisa', () => {
  for (const cmd of ['usar pe de cabra na porta', 'abrir a porta com o pé de cabra', 'forçar porta'.replace('forçar', 'empurrar') + ' com alavanca', 'usa a barra na porta']) {
    const g = game();
    g.run('abrir caixa'); g.run('pegar alavanca');
    g.run(cmd);
    assert.equal(g.state.flags['porta-aberta'], true, cmd);
  }
});

test('"usar X" sozinho completa o alvo quando só há um possível', () => {
  const g = game();
  g.run('abrir caixa'); g.run('pegar pe de cabra');
  g.run('usar pe de cabra');
  // Dois alvos possíveis visíveis (porta e caixa): não adivinha.
  assert.equal(g.state.flags['porta-aberta'], false);
  const g2 = game();
  g2.run('abrir caixa'); g2.run('pegar pe de cabra'); g2.run('usar pe de cabra na porta'); g2.run('n');
  g2.run('levantar tapete'); // não está aqui
  // No pátio só existe uma regra possível para a chave velha: portão.
  g2.run('pegar chave');
  assert.match(g2.text('usar chave'), /nem entra/);
});

test('ambiguidade real gera pergunta, e a resposta resolve', () => {
  const g = game();
  g.run('levantar tapete'); g.run('pegar chave');
  g.run('abrir caixa'); g.run('pegar pe de cabra'); g.run('usar pe de cabra na porta'); g.run('n');
  g.run('pegar chave enferrujada');
  const before = g.state;
  const r = g.run('usar chave no portao');
  assert.equal(r.clarify, true);
  assert.match(r.text[0], /chave pequena ou uma chave enferrujada/);
  assert.equal(g.state, before, 'pergunta não muda estado');
  const r2 = g.run('a pequena');
  assert.equal(r2.ending, 'liberdade');
});

test('adjetivo desambigua direto', () => {
  const g = game();
  g.run('levantar tapete'); g.run('pegar chave');
  g.run('abrir caixa'); g.run('pegar pe de cabra'); g.run('usar pe de cabra na porta'); g.run('n');
  g.run('pegar a chave velha');
  assert.equal(g.where('chave-velha'), AW.INV);
  assert.match(g.text('usar a chave enferrujada no cadeado'), /nem entra/);
});

test('objeto inexistente ou fora de vista: não inventa', () => {
  const g = game();
  assert.match(g.text('pegar dragão'), /Não vejo/);
  assert.match(g.text('pegar chave'), /Não vejo/); // chave ainda escondida
  assert.match(g.text('examinar portao'), /Não vejo/); // está em outro lugar
});

test('verbo desconhecido: resposta útil e sem spoiler', () => {
  const t = game().text('xyzzy');
  assert.match(t, /Não entendi/);
  assert.doesNotMatch(t, /tapete|chave|alavanca/);
});

test('pronome retoma o último objeto', () => {
  const g = game();
  g.run('abrir caixa');
  g.run('examinar pe de cabra');
  g.run('pegar ele');
  assert.equal(g.where('pe-de-cabra'), AW.INV);
});

test('vários comandos numa linha', () => {
  const g = game();
  g.run('abrir caixa. pegar pe de cabra. usar pe de cabra na porta. n');
  assert.equal(g.state.location, 'patio');
});

// ------------------------------------------------------------- inventário e estado

test('consumível: falha não consome; sucesso consome', () => {
  const g = game();
  g.run('abrir caixa');
  // pé de cabra no chão, não na mão: a regra falha com explicação
  const s0 = g.state;
  const r = g.run('usar pe de cabra na porta');
  assert.equal(r.ok, false);
  assert.match(r.text[0], /segurando/);
  assert.equal(g.state, s0);
  assert.equal(g.where('pe-de-cabra'), 'deposito');
  g.run('pegar pe de cabra');
  g.run('usar pe de cabra na caixa');
  assert.equal(g.where('pe-de-cabra'), AW.INV, 'uso inútil não consome');
  g.run('usar pe de cabra na porta');
  assert.equal(g.where('pe-de-cabra'), AW.CONSUMED);
  assert.match(g.text('inventario'), /não carrega nada/);
});

test('ação inválida não altera estado nem conta turno', () => {
  const g = game();
  for (const cmd of ['n', 'pegar porta', 'largar chave', 'xyzzy', 'usar', 'pegar caixa', 'abrir portao']) {
    const s = g.state;
    const r = g.run(cmd);
    assert.equal(r.ok, false, cmd);
    assert.equal(g.state, s, cmd);
  }
  assert.equal(g.state.turn, 0);
});

test('repetição tem resposta explícita e não duplica item', () => {
  const g = game();
  g.run('abrir caixa');
  assert.match(g.text('abrir caixa'), /Já está aberta/);
  g.run('pegar pe de cabra');
  assert.match(g.text('pegar pe de cabra'), /já está com você/);
  g.run('levantar tapete');
  const s = AW.stable(g.state.items);
  g.run('levantar tapete');
  assert.equal(AW.stable(g.state.items), s);
});

test('pegar tudo / largar', () => {
  const g = game();
  g.run('abrir caixa'); g.run('levantar tapete');
  g.run('pegar tudo');
  assert.equal(g.where('pe-de-cabra'), AW.INV);
  assert.equal(g.where('chave-pequena'), AW.INV);
  assert.equal(g.where('caixa'), 'deposito');
  g.run('largar chave');
  assert.equal(g.where('chave-pequena'), 'deposito');
});

test('walkthrough completo, nas duas ordens possíveis', () => {
  const orders = [
    ['levantar tapete', 'pegar chave', 'abrir caixa', 'pegar pe de cabra', 'usar pe de cabra na porta', 'n', 'usar chave no portao'],
    ['abrir caixa', 'pegar pe de cabra', 'usar pe de cabra na porta', 'n', 's', 'levantar tapete', 'pegar chave', 'n', 'abrir portao com chave pequena']
  ];
  for (const cmds of orders) {
    const g = game();
    let last;
    for (const c of cmds) last = g.run(c);
    assert.equal(last.ending, 'liberdade', cmds.join(' / '));
    assert.equal(AW.currentArt(world, g.state), 'final-liberdade');
    assert.match(g.text('n'), /terminou/);
  }
});

test('arte acompanha o estado', () => {
  const g = game();
  assert.equal(AW.currentArt(world, g.state), 'deposito');
  g.run('abrir caixa'); g.run('pegar pe de cabra'); g.run('usar pe de cabra na porta');
  assert.equal(AW.currentArt(world, g.state), 'deposito-aberto');
});

test('gatilho de entrada roda uma vez só', () => {
  const g = game();
  g.run('abrir caixa'); g.run('pegar pe de cabra'); g.run('usar pe de cabra na porta');
  assert.match(g.text('n'), /cheiro de chuva/);
  g.run('s');
  assert.doesNotMatch(g.text('n'), /cheiro de chuva/);
});

// ------------------------------------------------------------- saves

test('save/load preserva estado', () => {
  const g = game();
  g.run('abrir caixa'); g.run('pegar pe de cabra');
  const saved = AW.serialize(world, g.state);
  const r = AW.load(world, saved);
  assert.equal(r.ok, true);
  assert.equal(AW.stable(r.state), AW.stable(g.state));
});

test('save corrompido, de outra versão ou de outro jogo é recusado', () => {
  const g = game();
  const saved = JSON.parse(AW.serialize(world, g.state));
  const tamper = JSON.parse(JSON.stringify(saved));
  tamper.state.items['pe-de-cabra'] = AW.INV;
  assert.match(AW.load(world, JSON.stringify(tamper)).error, /checksum/);
  assert.match(AW.load(world, JSON.stringify(Object.assign({}, saved, { contentVersion: '9.9.9' }))).error, /versão/);
  assert.match(AW.load(world, JSON.stringify(Object.assign({}, saved, { gameId: 'outro' }))).error, /outra aventura/);
  assert.match(AW.load(world, '{lixo').error, /ilegível/);
});

// ------------------------------------------------------------- propriedade

test('propriedade: 2000 comandos aleatórios nunca quebram invariantes', () => {
  let seed = 12345;
  const rnd = () => ((seed = (Math.imul(seed, 1103515245) + 12345) >>> 0) / 4294967296);
  const vocab = ['abrir', 'pegar', 'largar', 'usar', 'examinar', 'n', 's', 'l', 'quebrar', 'levantar', 'xyzzy', 'tudo',
    'caixa', 'porta', 'chave', 'pequena', 'velha', 'pe de cabra', 'tapete', 'portao', 'na', 'com', 'ele', 'i', 'olhar'];
  for (let run = 0; run < 20; run++) {
    const g = game();
    for (let i = 0; i < 100; i++) {
      const n = 1 + Math.floor(rnd() * 4);
      const cmd = Array.from({ length: n }, () => vocab[Math.floor(rnd() * vocab.length)]).join(' ');
      const before = g.state;
      const r = g.run(cmd);
      assert.deepEqual(AW.checkInvariants(world, g.state), [], cmd);
      assert.ok(!r.internalError, cmd);
      if (!r.ok && !r.restart) assert.equal(AW.stable(g.state), AW.stable(before), 'falha mudou estado: ' + cmd);
      if (g.state.ending) break;
    }
  }
});

test('determinismo: mesma sequência, mesmo resultado', () => {
  const cmds = ['abrir caixa', 'pegar tudo', 'usar pe de cabra na porta', 'n', 'pegar chave', 'olhar'];
  const a = game(); const b = game();
  const ta = cmds.map(c => a.text(c)); const tb = cmds.map(c => b.text(c));
  assert.deepEqual(ta, tb);
  assert.equal(AW.stable(a.state), AW.stable(b.state));
});

// ------------------------------------------------------------- build

test('build gera HTML único e offline', () => {
  const os = require('os');
  const fs = require('fs');
  const { build } = require('../tools/build.js');
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'aw-'));
  const r = build(path.join(__dirname, '../adventures/teste-m0'), { out });
  assert.equal(r.ok, true, (r.problems || []).join('\n'));
  const html = fs.readFileSync(r.file, 'utf8');
  assert.doesNotMatch(html, /\b(src|href)=["']https?:/, 'nenhum recurso externo');
  assert.match(html, /data:image\/png;base64/);
  assert.ok(!html.includes('/*AW_'), 'todos os marcadores substituídos');
});

// ------------------------------------------------------------- botões

function padWorld(buttons) {
  const d = cloneDef();
  d.ui = { buttons };
  return AW.compile(d);
}

test('sem "ui.buttons" não há camada de botões', () => {
  assert.deepEqual(AW.padVerbs(world), []);
});

test('clickables: itens visíveis com frase que o parser resolve sem ambiguidade', () => {
  const w = padWorld(true);
  let s = AW.newGame(w);
  const c = AW.clickables(w, s);
  assert.ok(c.here.length > 0);
  for (const x of c.here.concat(c.held)) {
    const p = AW.parse(w, s, 'examinar ' + x.phrase, AW.newSession());
    assert.equal(p.kind, 'intent', x.phrase);
    assert.equal(p.object, x.id, x.phrase);
    assert.ok(!/^(o|a|um|uma) /.test(x.label), 'rótulo sem artigo: ' + x.label);
  }
});

test('duas chaves visíveis ganham frases diferentes', () => {
  const w = padWorld(true);
  let s = AW.newGame(w);
  s = Object.assign({}, s, { items: Object.assign({}, s.items, { 'chave-pequena': AW.INV, 'chave-velha': AW.INV }) });
  const c = AW.clickables(w, s);
  const phrases = c.held.filter(x => x.id.startsWith('chave')).map(x => x.phrase);
  assert.equal(phrases.length, 2);
  assert.notEqual(phrases[0], phrases[1]);
  for (const x of c.held) assert.equal(AW.parse(w, s, 'pegar ' + x.phrase, AW.newSession()).object, x.id);
});

test('clickable: false esconde cenário dos botões', () => {
  const d = cloneDef();
  d.ui = { buttons: true };
  d.items.tapete.clickable = false;
  const w = AW.compile(d);
  const ids = AW.clickables(w, AW.newGame(w)).here.map(x => x.id);
  assert.ok(!ids.includes('tapete'));
});

test('saídas viram botões com comando de movimento', () => {
  const w = padWorld(true);
  const s = AW.newGame(w);
  const ex = AW.clickables(w, s).exits;
  assert.ok(ex.length > 0);
  for (const x of ex) {
    const p = AW.parse(w, s, x.cmd, AW.newSession());
    assert.equal(p.verb, 'ir', x.cmd);
  }
});

test('microaventura é vencível só clicando, sem ficar preso', () => {
  const w = padWorld(['olhar', 'pegar', 'usar', 'abrir', 'empurrar', 'mover', 'falar']);
  const r = AW.exploreClicks(w);
  assert.deepEqual(r.missingEndings, []);
  assert.equal(r.softlocks.length, 0);
  assert.equal(r.truncated, false);
});

test('verbos de botão desconhecidos são ignorados', () => {
  assert.deepEqual(padWorld(['olhar', 'voar']).ui && AW.padVerbs(padWorld(['olhar', 'voar'])), ['olhar']);
});

// ---------------------------------------------------------------- motor 0.4

test('compareLanguages aponta diferença de estrutura e ignora texto', () => {
  const a = JSON.parse(JSON.stringify(DEF));
  const b = JSON.parse(JSON.stringify(a));
  b.meta.title = 'Інша назва';
  assert.deepStrictEqual(AW.compareLanguages(a, b), []);
  b.rules[0].when = { flag: 'outra' };
  b.rules.pop();
  assert.ok(AW.compareLanguages(a, b).length > 0);
});

test('botões por lugar, item de ação e botão de toque', () => {
  const d = JSON.parse(JSON.stringify(DEF));
  const here = d.start.location;
  d.ui = { buttons: ['olhar', 'cantar'], input: false, padVerbs: { cantar: { label: 'Cantar', cmd: 'cantar' } } };
  d.lexicon = d.lexicon || {};
  d.lexicon.verbs = Object.assign({ cantar: ['cantar'] }, d.lexicon.verbs);
  d.flags['ja-cantou'] = false;
  d.items.palco = { name: 'palco', nouns: ['palco'], at: here, act: 'cantar' };
  d.rules.push({ id: 'canta', verb: 'cantar', object: 'palco', text: 'Lá.', do: [{ set: { 'ja-cantou': true } }] });
  d.locations[here].verbs = [{ when: { flag: 'ja-cantou' }, verbs: ['olhar'] }, { verbs: ['cantar'] }];
  assert.deepEqual(AW.validate(d).filter(i => i.level === 'erro'), []);
  const w = AW.compile(d);
  const s = AW.newGame(w);
  assert.deepEqual(AW.padVerbs(w, s), ['cantar']);
  assert.deepEqual(AW.clickables(w, s).acts, [{ id: 'palco', label: 'palco', act: 'cantar' }]);
  const r = AW.stepIntent(w, s, AW.newSession(), { kind: 'intent', verb: 'cantar', object: 'palco', with: null });
  assert.deepEqual(AW.padVerbs(w, r.state), ['olhar']);
  d.locations[here].verbs = ['assobiar'];
  assert.ok(AW.validate(d).some(i => i.level === 'erro' && /assobiar/.test(i.msg)));
});
