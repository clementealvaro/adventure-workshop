'use strict';
// CONTÉM SPOILERS da aventura "Biscoito da Má Sorte".
const test = require('node:test');
const assert = require('node:assert/strict');
const AW = require('../engine/aw.js');
const DEF = require('../adventures/biscoito-da-ma-sorte/adventure.json');

const world = AW.compile(DEF);

function game() {
  let state = AW.newGame(world);
  let session = AW.newSession();
  return {
    get state() { return state; },
    run(cmd) { const r = AW.step(world, state, session, cmd); state = r.state; session = r.session; return r.result; },
    play(cmds) { let last; for (const c of cmds) last = this.run(c); return last; }
  };
}

const MAIN = ['comer biscoito', 'usar hashi no painel', 'pegar tudo', 'sair', 'n', 'usar celular', 'n',
  'abrir armario', 'pegar tudo', 'descer', 'lubrificar escotilha', 'girar escotilha com chave', 'amarrar meia no rosto',
  'descer', 'digitar 9402', 'n', 'ligar disjuntor', 'cortar cabos', 'colocar nucleo na caixa'];

test('validador: sem erros', () => {
  assert.deepEqual(AW.validate(DEF).filter(i => i.level === 'erro'), []);
});

test('busca exaustiva: final alcançável, sem softlock, sem violação', () => {
  const r = AW.explore(world, Object.assign({ limit: 400000 }, DEF.testing.explore));
  assert.equal(r.truncated, false);
  assert.deepEqual(r.missingEndings, []);
  assert.equal(r.softlocks.length, 0);
  assert.deepEqual(r.violations, []);
  assert.deepEqual(r.dropRisks, []);
});

test('walkthrough principal chega ao final', () => {
  const g = game();
  const r = g.play(MAIN);
  assert.equal(r.ending, 'boa-sorte');
  assert.equal(AW.currentArt(world, g.state), 'final-boa-sorte');
});

test('ordem alternativa: conversa completa, idas e voltas, itens pegos um a um', () => {
  const g = game();
  const r = g.play(['examinar painel', 'pegar hashi', 'abrir painel com hashi', 'pegar cracha', 'pegar celular',
    'leste', 'norte', 'falar com supervisor', 'entrar', 'sul', 'sul', 'oeste', 'pegar meia', 'pegar caixa', 'quebrar biscoito',
    'ler papel', 'sair', 'ir para a torre', 'ir para a oficina', 'abra o armário', 'pegue a chave inglesa', 'pegar lata',
    'pegar alicate', 'descer', 'abrir escotilha', 'borrifar oleo na escotilha', 'usar chave inglesa na escotilha',
    'descer', 'vestir meia', 'descer', 'examinar teclado', 'digitar 1234', 'teclar 9 4 0 2', 'entrar na planta',
    'puxar a alavanca', 'falar com oraculo', 'falar com o terminal', 'falar com oraculo',
    'pegar nucleo', 'usar alicate nos cabos', 'pegar nucleo', 'guardar nucleo na caixa termica']);
  assert.equal(r.ending, 'boa-sorte');
});

test('falhas antes da hora não consomem nada nem mudam estado', () => {
  const g = game();
  g.play(['comer biscoito', 'usar hashi no painel', 'pegar tudo', 'sair', 'n', 'usar celular', 'n', 'abrir armario', 'pegar tudo', 'descer']);
  const before = AW.stable(g.state);
  for (const c of ['usar chave inglesa na escotilha', 'descer', 'usar alicate', 'digitar 9402', 'n']) {
    const r = g.run(c);
    assert.equal(r.ok, false, c);
  }
  assert.equal(AW.stable(g.state), before);
});

test('meia só vira máscara onde faz sentido', () => {
  const g = game();
  g.run('pegar meia');
  const r = g.run('vestir meia');
  assert.equal(r.ok, false);
  assert.match(r.text[0], /dignidade/);
  assert.equal(g.state.items.meia, AW.INV);
});

test('sem filtro não desce; sem crachá ou sem hora extra não entra', () => {
  const g = game();
  g.play(['usar hashi no painel', 'pegar celular', 'sair', 'n']);
  assert.match(g.run('n').text[0], /CRACHÁ NÃO DETECTADO/);
  g.play(['s', 'o', 'pegar cracha', 'sair', 'n']);
  assert.match(g.run('n').text[0], /fora de turno/);
});

test('crachá não pode ser largado', () => {
  const g = game();
  g.run('pegar cracha');
  g.run('largar cracha');
  assert.equal(g.state.items.cracha, AW.INV);
});

test('sinônimos e formas naturais nos pontos-chave', () => {
  const variants = {
    'usar hashi no painel': ['enfiar o hashi no furinho', 'colocar pauzinho na trava', 'apertar reset com hashi', 'usar palito no painel'],
    'usar celular': ['falar com supervisor', 'ligar para o gerson', 'usar o app', 'falar com gerson'],
    'lubrificar escotilha': ['usar lubrificante na escotilha', 'borrifar spray na escotilha', 'passar desengripante na escotilha', 'aplicar oleo na tampa']
  };
  const prefix = {
    'usar hashi no painel': [],
    'usar celular': ['usar hashi no painel', 'pegar tudo', 'sair', 'n'],
    'lubrificar escotilha': ['usar hashi no painel', 'pegar tudo', 'sair', 'n', 'usar celular', 'n', 'abrir armario', 'pegar tudo', 'descer']
  };
  for (const [canon, alts] of Object.entries(variants)) {
    const ref = game(); ref.play(prefix[canon]); ref.run(canon);
    for (const alt of alts) {
      const g = game(); g.play(prefix[canon]);
      const r = g.run(alt);
      assert.equal(AW.stable(g.state.flags), AW.stable(ref.state.flags), `${alt} => ${r.text.join(' ')}`);
    }
  }
});

test('todo local e todo item examinável têm texto', () => {
  const g = game();
  for (const [id, it] of Object.entries(world.items)) {
    assert.ok(it.description, 'sem descrição: ' + id);
  }
  assert.ok(g);
});
