'use strict';
// CONTÉM SPOILERS da aventura "Cópia Não Autorizada".
const test = require('node:test');
const assert = require('node:assert/strict');
const AW = require('../engine/aw.js');
const DEF = require('../adventures/copia-nao-autorizada/adventure.json');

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

const CRETACEO = ['digitar 7012', 'pegar facao', 'abrir estojo', 'pegar manta', 'n', 'cortar cica com facao', 's', 'l',
  'dar folhas para gertrudes', 'l', 'l', 'dar manta ao leleco', 'pegar celula', 'o', 'o', 'o', 'n',
  'colocar celula no console', 'entrar no portal'];
const SEDE = ['quebrar vidro com facao', 'l', 'falar com recepcionista', 'falar com recepcionista', 'examinar placa',
  'digitar 2129', 'n', 'digitar 2129', 'digitar acampamento', 's', 'l', 'falar com clone', 'falar com clone',
  'dar ordem ao clone', 'o', 'o', 'desligar console'];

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
  const r = g.play([...CRETACEO, ...SEDE]);
  assert.equal(r.ending, 'so-um');
  assert.equal(AW.currentArt(world, g.state), 'final-so-um');
});

test('ordem alternativa e sinônimos', () => {
  const g = game();
  const r = g.play(['ler o caderno', 'examinar crachá', 'examinar mural', 'teclar 7 0 1 2', 'pegue o facão', 'abra o estojo',
    'pegar tudo', 'ir para a plataforma', 'examinar console', 'podar a cica com o facão', 'ir para o acampamento',
    'ir para a trilha', 'alimentar gertrudes com as folhas', 'ir para o rio', 'atravessar o rio', 'oferecer pau de selfie ao leleco',
    'trocar manta com leleco', 'pegar a célula', 'oeste', 'oeste', 'oeste', 'norte', 'encaixar a célula no console', 'pular no portal',
    'usar crachá na porta', 'abrir porta', 'usar facão na caixa', 'ir para o saguão', 'conversar com a lúcia', 'conversar com a lúcia',
    'digitar 2 1 2 9', 'entrar na sala', 'teclar 2129', 'digitar cretaceo', 'sul', 'ir para a copa', 'entregar a ordem de serviço ao otávio',
    'ir para o saguão', 'ir para o laboratório', 'apertar o console']);
  assert.equal(r.ending, 'so-um');
});

test('pegar a célula sem troca faz fugir e não muda nada além do lugar', () => {
  const g = game();
  g.play(CRETACEO.slice(0, 11));
  const before = AW.stable(Object.assign({}, g.state, { location: null, turn: 0 }));
  const r = g.run('pegar celula');
  assert.equal(r.ok, true);
  assert.equal(g.state.location, 'trilha');
  assert.equal(AW.stable(Object.assign({}, g.state, { location: null, turn: 0 })), before);
});

test('falhas antes da hora não consomem nada nem mudam estado', () => {
  const g = game();
  g.play(['digitar 7012', 'pegar facao', 'abrir estojo', 'pegar manta', 'n']);
  const before = AW.stable(g.state);
  for (const c of ['entrar no portal', 'colocar manta no console', 'ligar console', 'pegar cica', 'digitar 1234', 'dar manta ao leleco']) g.run(c);
  assert.equal(AW.stable(Object.assign({}, g.state, { turn: 0 })), AW.stable(Object.assign(JSON.parse(before), { turn: 0 })));
});

test('desligar o portal antes do clone ir embora é recusado', () => {
  const g = game();
  g.play(CRETACEO);
  const before = AW.stable(Object.assign({}, g.state, { turn: 0 }));
  const r = g.run('desligar console');
  assert.match(r.text.join(' '), /problema do lado de dentro/);
  assert.equal(AW.stable(Object.assign({}, g.state, { turn: 0 })), before);
});

test('ordem de serviço exige login, e só uma', () => {
  const g = game();
  g.play([...CRETACEO, 'quebrar vidro com facao', 'l', 'digitar 2129', 'n']);
  assert.equal(g.run('digitar acampamento').ok, false);
  g.run('digitar 2129');
  assert.equal(g.run('digitar campinas').ok, true);
  assert.equal(g.state.items.ordem, '@nenhum');
  g.run('digitar acampamento');
  assert.equal(g.state.items.ordem, AW.INV);
  assert.equal(g.run('digitar acampamento').ok, false);
});

test('depois que o clone vai, não dá pra voltar ao Cretáceo', () => {
  const g = game();
  const all = [...CRETACEO, ...SEDE];
  g.play(all.slice(0, all.length - 1));
  assert.equal(g.run('entrar no portal').ok, false);
});
