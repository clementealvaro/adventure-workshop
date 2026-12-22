/*
 * Adventure Workshop — motor (aw.js)
 *
 * Um arquivo só, sem dependências. Roda no navegador (window.AW) e no Node
 * (require). Tudo aqui é determinístico: a mesma aventura, o mesmo estado e o
 * mesmo comando produzem sempre o mesmo resultado.
 *
 * Contratos (handover §10):
 *   validate(def)                       -> issues[]
 *   compile(def)                        -> world  (def já validada, com índices)
 *   newGame(world)                      -> state
 *   parse(world, state, text, session)  -> intent | clarify | error
 *   execute(world, state, intent)       -> { state, result }   (atômico)
 *   step(world, state, session, text)   -> { state, session, result }
 *   serialize(world, state) / load(world, text)
 *   checkInvariants(world, state)       -> problemas[]
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.AW = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const ENGINE_VERSION = '0.4.0';
  const FORMAT = 'aw-adventure/1';
  const SAVE_FORMAT = 'aw-save/1';
  const SAVE_SCHEMA = 1;

  // Lugares especiais de um item.
  const INV = '@inventario';
  const NOWHERE = '@nenhum';     // ainda não existe no mundo (vai aparecer depois)
  const CONSUMED = '@consumido'; // usado e gasto; nunca volta
  const HERE = '@aqui';          // só em efeitos: "o local atual"
  const SPECIAL_PLACES = [INV, NOWHERE, CONSUMED];

  // ---------------------------------------------------------------- léxico

  // Verbo canônico -> formas explícitas. Flexões simples (imperativo e 1ª
  // pessoa) são geradas automaticamente a partir dos infinitivos.
  const DEFAULT_VERBS = {
    olhar: ['olhar', 'observar', 'olhe', 'olha'],
    examinar: ['examinar', 'x', 'inspecionar', 'analisar', 'investigar', 'checar',
      'verificar', 'estudar', 'ler', 'vasculhar', 'revistar', 'procurar', 'ver'],
    pegar: ['pegar', 'apanhar', 'agarrar', 'recolher', 'coletar', 'levar', 'catar',
      'tomar', 'guardar', 'pegue'],
    largar: ['largar', 'soltar', 'deixar', 'descartar', 'abandonar'],
    inventario: ['inventario', 'i', 'inv', 'itens', 'invent'],
    ir: ['ir', 'andar', 'caminhar', 'seguir', 'correr', 'va', 'vai', 'vou', 'siga'],
    usar: ['usar', 'utilizar', 'aplicar', 'empregar'],
    abrir: ['abrir', 'destrancar', 'escancarar'],
    fechar: ['fechar', 'trancar'],
    empurrar: ['empurrar', 'pressionar', 'apertar'],
    puxar: ['puxar'],
    mover: ['mover', 'arrastar', 'deslocar', 'levantar', 'erguer'],
    falar: ['falar', 'conversar', 'perguntar', 'dizer', 'chamar'],
    dar: ['dar', 'entregar', 'oferecer', 'mostrar'],
    colocar: ['colocar', 'por', 'botar', 'inserir', 'encaixar', 'meter', 'enfiar'],
    ligar: ['ligar', 'acender', 'ativar'],
    desligar: ['desligar', 'apagar', 'desativar'],
    quebrar: ['quebrar', 'destruir', 'arrebentar', 'esmagar', 'partir', 'chutar', 'bater', 'golpear'],
    comer: ['comer', 'engolir', 'provar'],
    beber: ['beber', 'tomar gole'],
    cheirar: ['cheirar', 'farejar'],
    ouvir: ['ouvir', 'escutar'],
    tocar: ['tocar', 'sentir', 'apalpar', 'mexer'],
    esperar: ['esperar', 'aguardar', 'z'],
    ajuda: ['ajuda', 'ajudar', 'socorro', 'help', 'comandos'],
    dica: ['dica', 'pista', 'hint', 'dicas'],
    reiniciar: ['reiniciar', 'recomecar', 'restart']
  };

  // Verbos que não passam pelo mundo (não contam turno, não mudam estado).
  const META_VERBS = new Set(['inventario', 'ajuda', 'reiniciar', 'olhar', 'dica']);

  const DEFAULT_DIRECTIONS = {
    norte: ['norte', 'n'],
    sul: ['sul', 's'],
    leste: ['leste', 'l', 'este'],
    oeste: ['oeste', 'o'],
    cima: ['cima', 'subir', 'sobe', 'suba', 'acima', 'c', 'escada acima'],
    baixo: ['baixo', 'descer', 'desce', 'desca', 'abaixo', 'b'],
    dentro: ['dentro', 'entrar', 'entra', 'entre', 'adentro'],
    fora: ['fora', 'sair', 'sai', 'saia']
  };

  // Palavras descartadas na frase do objeto.
  const STOP = new Set(['o', 'os', 'as', 'um', 'uma', 'uns', 'umas', 'de', 'do', 'da',
    'dos', 'das', 'd', 'este', 'esta', 'esse', 'essa', 'aquele', 'aquela', 'meu',
    'minha', 'seu', 'sua', 'teu', 'tua', 'lado', 'perto', 'agora', 'entao', 'por', 'favor',
    'bem', 'mais', 'muito', 'pouco']);

  // "olhar ao redor", "olhar em volta": continua sendo olhar o lugar.
  const AROUND = new Set(['redor', 'volta', 'ambiente', 'lugar', 'local', 'aqui', 'tudo', 'sala']);

  // Preposições que separam objeto direto e indireto ("usar X na Y").
  // Antes do primeiro substantivo, são ignoradas ("falar com guarda").
  const PREPS = new Set(['a', 'ao', 'aos', 'em', 'no', 'na', 'nos', 'nas', 'num', 'numa',
    'com', 'sobre', 'contra', 'para', 'pra', 'pro', 'pros', 'pras', 'dentro', 'sob',
    'embaixo', 'debaixo', 'atras', 'ate', 'pelo', 'pela']);

  const PRONOUNS = new Set(['la', 'lo', 'las', 'los', 'ele', 'ela', 'eles', 'elas',
    'isso', 'isto', 'aquilo', 'nele', 'nela', 'dele', 'dela']);

  const ALL_WORDS = new Set(['tudo', 'todos', 'todas']);

  const DEFAULT_MESSAGES = {
    empty: 'Diga alguma coisa. AJUDA mostra exemplos.',
    unknownVerb: 'Não entendi essa. Tente algo como EXAMINAR, PEGAR, USAR X EM Y, IR NORTE, ou AJUDA.',
    unknownNoun: 'Não vejo nada assim por aqui.',
    needObject: 'O que você quer {verb}?',
    needWith: 'Com o quê?',
    ambiguous: 'Qual deles: {list}?',
    taken: 'Você pega {item}.',
    takenAllNone: 'Não há nada que dê para levar aqui.',
    alreadyHave: 'Isso já está com você.',
    cantTake: 'Isso não sai do lugar.',
    dropped: 'Você larga {item}.',
    notCarrying: 'Você não está carregando isso.',
    noExit: 'Não dá para ir por aí.',
    exitBlocked: 'O caminho está bloqueado.',
    where: 'Para onde?',
    inventoryEmpty: 'Você não carrega nada.',
    inventory: 'Você carrega: {list}.',
    noSpecial: 'Nada de especial.',
    nothingHappens: 'Nada acontece.',
    cantUse: 'Não vejo como usar isso aqui.',
    wait: 'O tempo passa.',
    noHint: 'Nenhuma dica agora. Explore, examine tudo, fale com quem encontrar.',
    ended: 'Esta história terminou. Digite REINICIAR para começar de novo.',
    youSee: 'Você vê aqui: {list}.',
    exits: 'Saídas: {list}.',
    noExits: 'Nenhuma saída óbvia.',
    and: 'e',
    or: 'ou',
    dirNames: {},
    help: 'Escreva o que quer fazer, em português simples. Exemplos: OLHAR, EXAMINAR MESA, PEGAR CHAVE, USAR CHAVE NA PORTA, ABRIR PORTA COM CHAVE, IR NORTE (ou só N), INVENTÁRIO (ou I). Acentos e artigos são opcionais.'
  };

  // ------------------------------------------------------------- utilidades

  function normalize(text) {
    return String(text == null ? '' : text)
      .toLowerCase()
      .normalize('NFD').replace(/[\u0300-\u036f]/g, '')
      .replace(/[-_]/g, ' ')
      .replace(/[^a-z0-9\u0400-\u04ff\s]/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  function words(text) {
    const n = normalize(text);
    return n ? n.split(' ') : [];
  }

  function fill(template, vars) {
    return String(template).replace(/\{(\w+)\}/g, (_, k) => (k in vars ? vars[k] : '{' + k + '}'));
  }

  function clone(x) { return JSON.parse(JSON.stringify(x)); }

  function asArray(x) { return x == null ? [] : Array.isArray(x) ? x : [x]; }

  // Hash FNV-1a 32 bits: integridade do save (não é segurança).
  function checksum(str) {
    let h = 0x811c9dc5;
    for (let i = 0; i < str.length; i++) {
      h ^= str.charCodeAt(i);
      h = Math.imul(h, 0x01000193) >>> 0;
    }
    return h.toString(16).padStart(8, '0');
  }

  // Serialização estável (chaves ordenadas) para hash e comparação de estados.
  function stable(x) {
    if (Array.isArray(x)) return '[' + x.map(stable).join(',') + ']';
    if (x && typeof x === 'object') {
      return '{' + Object.keys(x).sort().map(k => JSON.stringify(k) + ':' + stable(x[k])).join(',') + '}';
    }
    return JSON.stringify(x);
  }

  // Gera flexões simples de um infinitivo: pegar -> pega, pegue, pego.
  function inflections(verb) {
    if (verb.includes(' ') || verb.length < 4) return [];
    const stem = verb.slice(0, -2);
    const end = verb.slice(-2);
    if (end === 'ar') {
      const forms = [stem + 'a', stem + 'o', stem + 'e'];
      if (stem.endsWith('c')) forms.push(stem.slice(0, -1) + 'que');
      if (stem.endsWith('g')) forms.push(stem + 'ue');
      return forms;
    }
    if (end === 'er' || end === 'ir') return [stem + 'e', stem + 'a', stem + 'o'];
    return [];
  }

  // ------------------------------------------------------------ validação

  const COND_KEYS = ['all', 'any', 'not', 'flag', 'is', 'has', 'at', 'here', 'item', 'in', 'visited'];
  const EFFECT_KEYS = ['set', 'move', 'consume', 'take', 'goto', 'say', 'end', 'art'];

  /**
   * Valida uma AdventureDefinition crua (JSON). Não lança: devolve a lista de
   * problemas. level 'erro' bloqueia build; 'aviso' é para olhar com atenção.
   */
  function validate(def) {
    const issues = [];
    const err = (path, msg) => issues.push({ level: 'erro', path, msg });
    const warn = (path, msg) => issues.push({ level: 'aviso', path, msg });

    if (!def || typeof def !== 'object') { err('', 'definição não é um objeto'); return issues; }
    if (def.format !== FORMAT) err('format', `esperado "${FORMAT}"`);

    const meta = def.meta || {};
    if (!def.meta) err('meta', 'faltando');
    for (const k of ['id', 'title', 'version']) if (!meta[k]) err('meta.' + k, 'obrigatório');
    if (meta.id && !/^[a-z0-9][a-z0-9-]*$/.test(meta.id)) err('meta.id', 'use só a-z, 0-9 e hífen');
    if (meta.kind && !['teste', 'aventura'].includes(meta.kind)) err('meta.kind', 'use "teste" ou "aventura"');
    if (meta.scale && !['XS', 'P', 'M', 'G', 'XL'].includes(meta.scale)) err('meta.scale', 'use XS, P, M, G ou XL');

    const locations = def.locations || {};
    const items = def.items || {};
    const flags = def.flags || {};
    const endings = def.endings || {};
    const art = def.art || {};
    const rules = def.rules || [];
    if (!Object.keys(locations).length) err('locations', 'pelo menos um local');
    if (!Object.keys(endings).length) err('endings', 'pelo menos um final');
    if (!Array.isArray(rules)) err('rules', 'deve ser uma lista');

    // IDs únicos entre tipos (evita "chave" ser local e item ao mesmo tempo)
    const seen = {};
    const kinds = { locations, items, endings, art };
    for (const [kind, coll] of Object.entries(kinds)) {
      for (const id of Object.keys(coll)) {
        if (!/^[a-z0-9][a-z0-9-]*$/.test(id)) err(`${kind}.${id}`, 'id: use só a-z, 0-9 e hífen');
        if (kind !== 'art' && seen[id]) err(`${kind}.${id}`, `id repetido (também em ${seen[id]})`);
        if (kind !== 'art') seen[id] = kind;
      }
    }

    const isLoc = id => Object.prototype.hasOwnProperty.call(locations, id);
    const isItem = id => Object.prototype.hasOwnProperty.call(items, id);
    const isFlag = id => Object.prototype.hasOwnProperty.call(flags, id);
    const isArt = id => Object.prototype.hasOwnProperty.call(art, id);
    const isEnding = id => Object.prototype.hasOwnProperty.call(endings, id);

    const usedFlags = new Set();
    const settableFlags = new Set();

    function checkCond(c, path) {
      if (c == null) return;
      if (Array.isArray(c)) { c.forEach((x, i) => checkCond(x, `${path}[${i}]`)); return; }
      if (typeof c !== 'object') { err(path, 'condição deve ser objeto'); return; }
      for (const k of Object.keys(c)) if (!COND_KEYS.includes(k)) err(path, `chave de condição desconhecida "${k}"`);
      if ('all' in c) checkCond(c.all, path + '.all');
      if ('any' in c) asArray(c.any).forEach((x, i) => checkCond(x, `${path}.any[${i}]`));
      if ('not' in c) checkCond(c.not, path + '.not');
      if ('flag' in c) { usedFlags.add(c.flag); if (!isFlag(c.flag)) err(path, `flag não declarada "${c.flag}"`); }
      if ('has' in c && !isItem(c.has)) err(path, `item inexistente "${c.has}"`);
      if ('here' in c && !isItem(c.here)) err(path, `item inexistente "${c.here}"`);
      if ('at' in c && !isLoc(c.at)) err(path, `local inexistente "${c.at}"`);
      if ('visited' in c && !isLoc(c.visited)) err(path, `local inexistente "${c.visited}"`);
      if ('item' in c) {
        if (!isItem(c.item)) err(path, `item inexistente "${c.item}"`);
        if (!('in' in c)) err(path, '"item" exige "in"');
        else if (!isLoc(c.in) && !SPECIAL_PLACES.includes(c.in)) err(path, `lugar inexistente "${c.in}"`);
      }
    }

    function checkEffects(list, path) {
      asArray(list).forEach((e, i) => {
        const p = `${path}[${i}]`;
        if (!e || typeof e !== 'object') { err(p, 'efeito deve ser objeto'); return; }
        const keys = Object.keys(e);
        if (keys.length !== 1) err(p, 'um efeito por objeto');
        for (const k of keys) if (!EFFECT_KEYS.includes(k)) err(p, `efeito desconhecido "${k}"`);
        if (e.set) for (const f of Object.keys(e.set)) {
          settableFlags.add(f);
          if (!isFlag(f)) err(p, `flag não declarada "${f}"`);
        }
        if (e.move) for (const [it, to] of Object.entries(e.move)) {
          if (!isItem(it)) err(p, `item inexistente "${it}"`);
          if (!isLoc(to) && ![INV, NOWHERE, HERE].includes(to)) err(p, `destino inválido "${to}" (use local, @aqui, @inventario ou @nenhum)`);
        }
        for (const it of asArray(e.consume)) if (!isItem(it)) err(p, `item inexistente "${it}"`);
        for (const it of asArray(e.take)) if (!isItem(it)) err(p, `item inexistente "${it}"`);
        if ('goto' in e && !isLoc(e.goto)) err(p, `local inexistente "${e.goto}"`);
        if ('end' in e && !isEnding(e.end)) err(p, `final inexistente "${e.end}"`);
        if ('art' in e && !isArt(e.art)) err(p, `arte inexistente "${e.art}"`);
      });
    }

    function checkText(x, path) {
      if (typeof x === 'string') return;
      if (Array.isArray(x)) {
        x.forEach((v, i) => {
          if (!v || typeof v.text !== 'string') err(`${path}[${i}]`, 'variante precisa de "text"');
          else checkCond(v.when, `${path}[${i}].when`);
        });
        return;
      }
      err(path, 'texto deve ser string ou lista de {when, text}');
    }

    function checkArtRef(x, path) {
      if (x == null) return;
      if (typeof x === 'string') { if (!isArt(x)) err(path, `arte inexistente "${x}"`); return; }
      if (Array.isArray(x)) {
        x.forEach((v, i) => {
          if (!v || !isArt(v.art)) err(`${path}[${i}]`, `arte inexistente "${v && v.art}"`);
          checkCond(v && v.when, `${path}[${i}].when`);
        });
        return;
      }
      err(path, 'arte deve ser id ou lista de {when, art}');
    }

    // start
    const start = def.start || {};
    if (!start.location) err('start.location', 'obrigatório');
    else if (!isLoc(start.location)) err('start.location', `local inexistente "${start.location}"`);
    checkArtRef(def.intro && def.intro.art, 'intro.art');

    // flags: valor inicial precisa ser primitivo
    for (const [f, v] of Object.entries(flags)) {
      if (v !== null && typeof v === 'object') err('flags.' + f, 'valor inicial deve ser booleano, número ou texto');
    }

    // locais
    const dirNames = new Set(Object.keys(DEFAULT_DIRECTIONS));
    for (const [id, loc] of Object.entries(locations)) {
      const p = 'locations.' + id;
      if (!loc.name) err(p + '.name', 'obrigatório');
      if (loc.description == null) err(p + '.description', 'obrigatório');
      else checkText(loc.description, p + '.description');
      if (loc.art == null) warn(p + '.art', 'local sem arte');
      checkArtRef(loc.art, p + '.art');
      if (loc.verbs != null) {
        if (!Array.isArray(loc.verbs)) err(p + '.verbs', 'deve ser lista de botões ou de { when, verbs }');
        else {
          const known = v => PAD_VERBS[v] || ((def.ui && def.ui.padVerbs) || {})[v];
          const check = (list, vp) => asArray(list).forEach(v => { if (!known(v)) err(vp, `botão desconhecido "${v}"`); });
          if (loc.verbs.length && typeof loc.verbs[0] === 'object') loc.verbs.forEach((v, i) => { checkCond(v.when, `${p}.verbs[${i}].when`); check(v.verbs, `${p}.verbs[${i}]`); });
          else check(loc.verbs, p + '.verbs');
        }
      }
      if (loc.curtain != null && !(loc.curtain > 0)) err(p + '.curtain', 'deve ser um tempo em milissegundos');
      for (const [dir, ex] of Object.entries(loc.exits || {})) {
        const ep = `${p}.exits.${dir}`;
        if (!dirNames.has(dir)) err(ep, `direção desconhecida (use ${[...dirNames].join(', ')})`);
        const to = typeof ex === 'string' ? ex : ex && ex.to;
        if (!isLoc(to)) err(ep, `destino inexistente "${to}"`);
        if (ex && typeof ex === 'object') {
          checkCond(ex.when, ep + '.when');
          if (ex.else != null) checkText(ex.else, ep + '.else');
        }
      }
    }

    // itens
    const nounOwners = {};
    for (const [id, it] of Object.entries(items)) {
      const p = 'items.' + id;
      if (!it.name) err(p + '.name', 'obrigatório');
      if (!Array.isArray(it.nouns) || !it.nouns.length) err(p + '.nouns', 'pelo menos um substantivo');
      else for (const n of it.nouns) {
        const k = normalize(n);
        (nounOwners[k] = nounOwners[k] || []).push(id);
        if (STOP.has(k) || PREPS.has(k)) err(p + '.nouns', `"${n}" é palavra descartada pelo parser`);
      }
      const at = it.at;
      if (at == null) err(p + '.at', 'obrigatório (local, @inventario ou @nenhum)');
      else if (!isLoc(at) && at !== INV && at !== NOWHERE) err(p + '.at', `lugar inexistente "${at}"`);
      if (it.description != null) checkText(it.description, p + '.description');
      checkCond(it.visibleWhen, p + '.visibleWhen');
      if (it.tap != null && !(PAD_VERBS[it.tap] || ((def.ui && def.ui.padVerbs) || {})[it.tap])) err(p + '.tap', `botão desconhecido "${it.tap}"`);
      if (it.act != null && !(DEFAULT_VERBS[it.act] || ((def.lexicon && def.lexicon.verbs) || {})[it.act])) err(p + '.act', `verbo desconhecido "${it.act}"`);
    }
    for (const [n, owners] of Object.entries(nounOwners)) {
      if (owners.length > 1) {
        // Só é problema se não houver adjetivo que diferencie.
        const noAdj = owners.filter(o => !(items[o].adjectives || []).length);
        if (noAdj.length > 1) warn('items', `"${n}" é nome de ${owners.join(', ')} sem adjetivo que diferencie`);
      }
    }

    // regras
    const freeform = new Set(((def.lexicon && def.lexicon.freeform) || []));
    const knownVerbs = new Set([...Object.keys(DEFAULT_VERBS), ...Object.keys((def.lexicon && def.lexicon.verbs) || {})]);
    const ruleIds = new Set();
    asArray(rules).forEach((r, i) => {
      const p = `rules[${i}]` + (r && r.id ? `(${r.id})` : '');
      if (!r || typeof r !== 'object') { err(p, 'regra deve ser objeto'); return; }
      if (!r.id) err(p + '.id', 'obrigatório');
      else if (ruleIds.has(r.id)) err(p + '.id', 'id de regra repetido');
      else ruleIds.add(r.id);
      if (r.on) {
        if (r.on !== 'enter') err(p + '.on', 'único gatilho suportado: "enter"');
        if (r.at && !isLoc(r.at)) err(p + '.at', `local inexistente "${r.at}"`);
      } else {
        const vs = asArray(r.verb);
        if (!vs.length) err(p + '.verb', 'obrigatório (ou use "on")');
        for (const v of vs) if (!knownVerbs.has(v)) err(p + '.verb', `verbo desconhecido "${v}" (declare em lexicon.verbs)`);
        for (const o of asArray(r.object)) if (!isItem(o)) err(p + '.object', `item inexistente "${o}"`);
        if (r.text != null) checkText(r.text, p + '.text');
        if (r.else != null) checkText(r.else, p + '.else');
        if (r.with && !isItem(r.with)) err(p + '.with', `item inexistente "${r.with}"`);
        if (r.with && !r.object) err(p + '.with', '"with" exige "object"');
        if (r.literal != null) {
          if (typeof r.literal !== 'string' || !normalize(r.literal)) err(p + '.literal', 'deve ser texto não vazio');
          if (r.object) err(p + '.literal', '"literal" não combina com "object"');
          for (const v of vs) if (!freeform.has(v)) err(p + '.literal', `verbo "${v}" não está em lexicon.freeform`);
        }
        if (r.at && !isLoc(r.at)) err(p + '.at', `local inexistente "${r.at}"`);
      }
      checkCond(r.when, p + '.when');
      checkEffects(r.do, p + '.do');
      if (r.text == null && !asArray(r.do).some(e => e && (e.say || e.goto || e.end))) {
        warn(p, 'regra sem "text": o jogador não recebe resposta');
      }
    });

    // lexicon do autor
    const lexVerbs = (def.lexicon && def.lexicon.verbs) || {};
    for (const [v, forms] of Object.entries(lexVerbs)) {
      if (!Array.isArray(forms)) err('lexicon.verbs.' + v, 'deve ser lista de formas');
    }
    for (const v of freeform) if (!knownVerbs.has(v)) err('lexicon.freeform', `verbo desconhecido "${v}"`);

    // finais: cada um com arte exclusiva (OBR-09)
    const locArts = new Set();
    for (const loc of Object.values(locations)) {
      for (const a of asArray(loc.art)) locArts.add(typeof a === 'string' ? a : a && a.art);
    }
    const endingArts = {};
    for (const [id, e] of Object.entries(endings)) {
      const p = 'endings.' + id;
      if (!e.title) err(p + '.title', 'obrigatório');
      if (!e.text) err(p + '.text', 'obrigatório');
      if (!e.art) err(p + '.art', 'todo final precisa de arte própria');
      else if (!isArt(e.art)) err(p + '.art', `arte inexistente "${e.art}"`);
      else {
        if (locArts.has(e.art)) err(p + '.art', 'arte do final não pode ser a mesma de um local');
        if (endingArts[e.art]) err(p + '.art', `arte compartilhada com o final "${endingArts[e.art]}"`);
        endingArts[e.art] = id;
      }
    }
    const endReachable = asArray(rules).some(r => asArray(r && r.do).some(e => e && e.end));
    if (!endReachable) err('rules', 'nenhuma regra leva a um final');

    // arte: manifesto mínimo
    for (const [id, a] of Object.entries(art)) {
      const p = 'art.' + id;
      if (!a.file) err(p + '.file', 'obrigatório');
      if (!Number.isInteger(a.width) || !Number.isInteger(a.height)) err(p, 'width e height inteiros obrigatórios');
      if (!['rascunho', 'candidato', 'final', 'teste'].includes(a.status)) err(p + '.status', 'use rascunho, candidato, final ou teste');
      if (meta.kind === 'aventura' && a.status !== 'final') warn(p + '.status', 'aventura real com arte não final');
    }

    // flags declaradas e nunca usadas / lidas mas nunca alteradas
    for (const f of Object.keys(flags)) {
      if (!usedFlags.has(f) && !settableFlags.has(f)) warn('flags.' + f, 'declarada e nunca usada');
      else if (usedFlags.has(f) && !settableFlags.has(f)) warn('flags.' + f, 'lida mas nunca alterada');
    }

    const hints = def.hints || [];
    if (!Array.isArray(hints)) err('hints', 'deve ser uma lista');
    else hints.forEach((h, i) => {
      const p = `hints[${i}]`;
      if (!h || !h.id) err(p, 'precisa de "id"');
      if (!Array.isArray(h.text) || !h.text.length || h.text.some(t => typeof t !== 'string')) err(p, '"text" deve ser lista de 1 a 3 textos (vago, claro, resposta)');
      checkCond(h.when, p + '.when');
    });

    return issues;
  }

  // ------------------------------------------------------------ compilação

  function compile(def) {
    const issues = validate(def).filter(i => i.level === 'erro');
    if (issues.length) {
      const e = new Error('Aventura inválida:\n' + issues.map(i => `- ${i.path}: ${i.msg}`).join('\n'));
      e.issues = issues;
      throw e;
    }
    const world = clone(def);
    world.messages = Object.assign({}, DEFAULT_MESSAGES, def.messages || {});
    world.flags = world.flags || {};
    world.rules = world.rules || [];
    world.art = world.art || {};

    // Léxico: autor > explícito padrão > flexões geradas.
    const verbMap = {};
    const genAuthor = {};
    const genDefault = {};
    const addForms = (canon, forms, gen) => {
      for (const f of forms) {
        const n = normalize(f);
        if (!n) continue;
        verbMap[n] = canon;
        for (const g of inflections(n)) if (!(g in gen)) gen[g] = canon;
      }
    };
    for (const [canon, forms] of Object.entries(DEFAULT_VERBS)) addForms(canon, forms, genDefault);
    // Formas do autor sobrescrevem as padrão, inclusive as flexões geradas.
    const authorVerbs = (def.lexicon && def.lexicon.verbs) || {};
    for (const [canon, forms] of Object.entries(authorVerbs)) addForms(canon, [canon].concat(forms), genAuthor);
    for (const gen of [genAuthor, genDefault]) {
      for (const [g, canon] of Object.entries(gen)) if (!(g in verbMap)) verbMap[g] = canon;
    }

    const dirMap = {};
    for (const [canon, forms] of Object.entries(DEFAULT_DIRECTIONS)) for (const f of forms) dirMap[normalize(f)] = canon;
    // Direções em outra língua: lexicon.dirs = { norte: ['північ', ...] }.
    for (const [canon, forms] of Object.entries((def.lexicon && def.lexicon.dirs) || {})) for (const f of forms) dirMap[normalize(f)] = canon;

    world._lex = {
      verbs: verbMap,
      dirs: dirMap,
      freeform: new Set((def.lexicon && def.lexicon.freeform) || []),
      // Palavras que o parser descarta nesta aventura ("amarrar meia no ROSTO").
      ignore: new Set(((def.lexicon && def.lexicon.ignore) || []).map(normalize)),
      preps: new Set(((def.lexicon && def.lexicon.preps) || []).map(normalize)),
      stop: new Set(((def.lexicon && def.lexicon.stop) || []).map(normalize)),
      all: new Set(((def.lexicon && def.lexicon.all) || []).map(normalize))
    };

    // Itens: defaults e vocabulário normalizado.
    for (const [id, it] of Object.entries(world.items || {})) {
      it.id = id;
      if (it.portable == null) it.portable = true;
      if (it.listed == null) it.listed = it.portable;
      it._nouns = it.nouns.map(n => words(n));
      it._adjs = new Set((it.adjectives || []).map(normalize));
    }
    world.items = world.items || {};
    return world;
  }

  // ------------------------------------------------------------ estado

  function newGame(world) {
    const items = {};
    for (const [id, it] of Object.entries(world.items)) items[id] = it.at;
    return {
      schemaVersion: SAVE_SCHEMA,
      gameId: world.meta.id,
      contentVersion: world.meta.version,
      location: world.start.location,
      items,
      flags: Object.assign({}, world.flags),
      visited: { [world.start.location]: true },
      fired: {},
      turn: 0,
      ending: null
    };
  }

  function test(world, s, c) {
    if (c == null) return true;
    if (Array.isArray(c)) return c.every(x => test(world, s, x));
    if ('all' in c && !test(world, s, c.all)) return false;
    if ('any' in c && !asArray(c.any).some(x => test(world, s, x))) return false;
    if ('not' in c && test(world, s, c.not)) return false;
    if ('flag' in c) {
      const v = s.flags[c.flag];
      if ('is' in c ? v !== c.is : !v) return false;
    }
    if ('has' in c && s.items[c.has] !== INV) return false;
    if ('here' in c && !isPresent(world, s, c.here)) return false;
    if ('at' in c && s.location !== c.at) return false;
    if ('item' in c && s.items[c.item] !== c.in) return false;
    if ('visited' in c && !s.visited[c.visited]) return false;
    return true;
  }

  function isPresent(world, s, id) {
    const where = s.items[id];
    if (where !== INV && where !== s.location) return false;
    const it = world.items[id];
    return !it.visibleWhen || test(world, s, it.visibleWhen);
  }

  function visibleItems(world, s) {
    return Object.keys(world.items).filter(id => isPresent(world, s, id));
  }

  function pickText(world, s, x) {
    if (x == null) return '';
    if (typeof x === 'string') return x;
    for (const v of x) if (test(world, s, v.when)) return v.text;
    return '';
  }

  function pickArt(world, s, x) {
    if (x == null) return null;
    if (typeof x === 'string') return x;
    for (const v of x) if (test(world, s, v.when)) return v.art;
    return null;
  }

  /** Arte que deveria estar na tela agora. */
  function currentArt(world, s) {
    if (s.ending) return world.endings[s.ending].art;
    return pickArt(world, s, world.locations[s.location].art);
  }

  function listJoin(arr, conj) {
    if (arr.length <= 1) return arr.join('');
    return arr.slice(0, -1).join(', ') + ' ' + (conj || 'e') + ' ' + arr[arr.length - 1];
  }

  function describeLocation(world, s) {
    const loc = world.locations[s.location];
    const out = [pickText(world, s, loc.description)];
    const loose = visibleItems(world, s).filter(id => s.items[id] === s.location && world.items[id].listed);
    if (loose.length) out.push(fill(world.messages.youSee, { list: listJoin(loose.map(id => world.items[id].name), world.messages.and) }));
    if (loc.showExits !== false) {
      // Uma direção por destino: "fora" e "leste" para o mesmo lugar viram só a primeira.
      const dests = new Set();
      const ex = openExits(world, s).filter(d => {
        const to = exitOf(loc, d).to;
        if (dests.has(to)) return false;
        dests.add(to);
        return true;
      });
      out.push(ex.length ? fill(world.messages.exits, { list: listJoin(ex.map(d => world.messages.dirNames[d] || d), world.messages.and) }) : world.messages.noExits);
    }
    return { title: loc.name, text: out.filter(Boolean) };
  }

  function exitOf(loc, dir) {
    const ex = (loc.exits || {})[dir];
    if (ex == null) return null;
    return typeof ex === 'string' ? { to: ex } : ex;
  }

  function openExits(world, s) {
    const loc = world.locations[s.location];
    return Object.keys(loc.exits || {}).filter(d => {
      const ex = exitOf(loc, d);
      if (ex.hidden && !test(world, s, ex.when)) return false;
      return true;
    });
  }

  // ------------------------------------------------------------ parser

  function scoreItem(it, toks) {
    let nounPos = -1;
    let nounLen = 0;
    for (const nw of it._nouns) {
      for (let i = 0; i + nw.length <= toks.length; i++) {
        let ok = true;
        for (let j = 0; j < nw.length; j++) {
          const t = toks[i + j];
          const n = nw[j];
          if (!(t === n || t === n + 's' || t === n + 'es' || (n.endsWith('ao') && (t === n.slice(0, -2) + 'oes' || t === n.slice(0, -2) + 'aes')))) { ok = false; break; }
        }
        if (ok && (nounPos < 0 || i < nounPos || (i === nounPos && nw.length > nounLen))) { nounPos = i; nounLen = nw.length; }
      }
    }
    if (nounPos < 0) return -1;
    let adj = 0;
    for (const t of toks) if (it._adjs.has(t) || it._adjs.has(t.replace(/s$/, ''))) adj++;
    return 1000 + nounLen * 50 + adj * 100 - nounPos * 10;
  }

  // Resolve uma frase nominal para itens visíveis.
  function resolve(world, s, toks, session, verb) {
    if (!toks.length) return { kind: 'none' };
    if (toks.some(t => ALL_WORDS.has(t) || (world._lex.all && world._lex.all.has(t)))) return { kind: 'all' };
    const vis = visibleItems(world, s);
    let best = -1;
    let found = [];
    for (const id of vis) {
      const sc = scoreItem(world.items[id], toks);
      if (sc < 0) continue;
      if (sc > best) { best = sc; found = [id]; } else if (sc === best) found.push(id);
    }
    if (found.length > 1 && verb) {
      // Desempate natural: "pegar" prefere o que está no chão; os demais
      // verbos preferem o que está na mão.
      const held = found.filter(id => s.items[id] === INV);
      const pref = verb === 'pegar' ? found.filter(id => s.items[id] !== INV) : held;
      if (pref.length === 1) found = pref;
    }
    if (found.length === 1) return { kind: 'item', id: found[0] };
    if (found.length > 1) return { kind: 'ambiguous', ids: found };
    if (toks.some(t => PRONOUNS.has(t)) && session && session.lastObject && isPresent(world, s, session.lastObject)) {
      return { kind: 'item', id: session.lastObject };
    }
    return { kind: 'missing' };
  }

  const isStop = (lx, t) => STOP.has(t) || !!(lx && lx.stop && lx.stop.has(t));
  const isPrep = (lx, t) => PREPS.has(t) || !!(lx && lx.preps && lx.preps.has(t));

  function splitPhrases(toks, lx) {
    const direct = [];
    const indirect = [];
    let cur = direct;
    for (const t of toks) {
      if (isStop(lx, t) || (lx && lx.ignore && lx.ignore.has(t))) continue;
      if (isPrep(lx, t)) { if (cur === direct && direct.length) cur = indirect; continue; }
      cur.push(t);
    }
    return { direct, indirect };
  }

  /**
   * Texto -> intenção. Não altera nada.
   * Retorna { kind: 'intent', verb, object, with, dir, all }
   *      ou { kind: 'clarify', slot, ids, intent }
   *      ou { kind: 'error', msg }
   */
  function parse(world, s, text, session) {
    const M = world.messages;
    const lx = world._lex;
    const toks = words(text);
    if (!toks.length) return { kind: 'error', msg: M.empty };

    // Direção sozinha: "n", "norte", "subir" (também "para o norte", "на північ").
    const joined = toks.join(' ');
    if (lx.dirs[joined]) return { kind: 'intent', verb: 'ir', dir: lx.dirs[joined] };
    const bare = toks.filter(t => !isPrep(lx, t) && !isStop(lx, t)).join(' ');
    if (bare && lx.dirs[bare]) return { kind: 'intent', verb: 'ir', dir: lx.dirs[bare] };

    let verb = null;
    let rest = null;
    if (toks.length > 1 && lx.verbs[toks[0] + ' ' + toks[1]]) { verb = lx.verbs[toks[0] + ' ' + toks[1]]; rest = toks.slice(2); }
    else if (lx.verbs[toks[0]]) { verb = lx.verbs[toks[0]]; rest = toks.slice(1); }
    else if (lx.dirs[toks[0]]) { verb = 'ir'; rest = toks; } // "entrar na casa", "subir escada"
    else return { kind: 'error', msg: M.unknownVerb };

    if (verb === 'ir') return parseGo(world, s, rest);

    // Verbos de texto livre ("digitar 9402", "dizer abracadabra"): a frase vai
    // crua para as regras, sem resolver objeto.
    if (lx.freeform.has(verb)) {
      const lit = rest.filter(t => !isStop(lx, t) && !isPrep(lx, t)).join('');
      return { kind: 'intent', verb, object: null, with: null, literal: lit };
    }

    // "olhar X" = examinar X; "olhar" sozinho = descrever o lugar.
    const sp = splitPhrases(rest, lx);
    const direct = sp.direct;
    let indirect = sp.indirect;
    if (verb === 'olhar' && direct.some(t => !AROUND.has(t))) verb = 'examinar';
    if (META_VERBS.has(verb) && verb !== 'olhar') return { kind: 'intent', verb };
    if (verb === 'olhar') return { kind: 'intent', verb };

    const intent = { kind: 'intent', verb, object: null, with: null };
    // Sem preposição ("dar pena kuts", "дати перо куцю"): tenta cortar a frase
    // em dois objetos diferentes, cada um sem ambiguidade.
    if (!indirect.length && direct.length > 1) {
      for (let k = 1; k < direct.length; k++) {
        const a = resolve(world, s, direct.slice(0, k), session, verb);
        const b = resolve(world, s, direct.slice(k), session, verb);
        if (a.kind === 'item' && b.kind === 'item' && a.id !== b.id) {
          intent.object = a.id; intent.with = b.id;
          return intent;
        }
      }
    }
    const r1 = resolve(world, s, direct, session, verb);
    if (r1.kind === 'all') intent.all = true;
    else if (r1.kind === 'item') intent.object = r1.id;
    else if (r1.kind === 'ambiguous') return { kind: 'clarify', slot: 'object', ids: r1.ids, intent };
    else if (r1.kind === 'missing') return { kind: 'error', msg: M.unknownNoun };

    const r2 = resolve(world, s, indirect, session, verb);
    if (r2.kind === 'item') intent.with = r2.id;
    else if (r2.kind === 'ambiguous') return { kind: 'clarify', slot: 'with', ids: r2.ids, intent };
    else if (r2.kind === 'missing') return { kind: 'error', msg: M.unknownNoun };

    return intent;
  }

  function parseGo(world, s, rest) {
    const lx = world._lex;
    const M = world.messages;
    const toks = rest.filter(t => !isStop(lx, t) && !isPrep(lx, t) || lx.dirs[t]);
    // Primeiro: saída por apelido ou nome do destino ("entrar na porta",
    // "ir para a cozinha").
    const content = toks.filter(t => !lx.dirs[t]);
    if (content.length) {
      const loc = world.locations[s.location];
      const matches = [];
      for (const d of openExits(world, s)) {
        const ex = exitOf(loc, d);
        const names = asArray(ex.aliases).concat(asArray(world.locations[ex.to].nouns)).map(words);
        if (names.some(nw => nw.length && nw.every(w => content.includes(w) || content.includes(w + 's')))) matches.push(d);
      }
      // Várias direções para o mesmo destino ("norte" e "dentro" dão na oficina) não são ambiguidade.
      const dests = new Set(matches.map(d => exitOf(loc, d).to));
      if (dests.size === 1) return { kind: 'intent', verb: 'ir', dir: matches[0] };
    }
    for (let i = 0; i < toks.length; i++) {
      const two = toks[i] + ' ' + (toks[i + 1] || '');
      if (lx.dirs[two]) return { kind: 'intent', verb: 'ir', dir: lx.dirs[two] };
      if (lx.dirs[toks[i]] && !(toks[i].length === 1 && toks.length > 1)) return { kind: 'intent', verb: 'ir', dir: lx.dirs[toks[i]] };
    }
    return { kind: 'error', msg: toks.length ? M.noExit : M.where };
  }

  // ------------------------------------------------------------ execução

  function ruleMatches(r, intent, s) {
    if (r.on) return false;
    if (!asArray(r.verb).includes(intent.verb)) return false;
    if (r.at && r.at !== s.location) return false;
    if (r.literal != null) return intent.literal === normalize(r.literal).replace(/ /g, '');
    const o = intent.object || null;
    const w = intent.with || null;
    const ros = r.object ? asArray(r.object) : [null];
    const rw = r.with || null;
    if (ros.includes(o) && rw === w) return true;
    // Simetria: "usar chave na porta" == "usar porta com chave".
    if (rw && r.symmetric !== false && ros.includes(w) && rw === o) return true;
    return false;
  }

  /**
   * Aplica uma intenção. Atômico: trabalha numa cópia e só devolve o novo
   * estado se a ação teve sucesso. Falha => mesmo objeto de estado de antes.
   */
  function execute(world, state, intent) {
    const M = world.messages;
    const fail = (msg, extra) => ({ state, result: Object.assign({ ok: false, text: [msg] }, extra || {}) });

    if (state.ending && intent.verb !== 'reiniciar' && intent.verb !== 'ajuda') return fail(M.ended);

    switch (intent.verb) {
      case 'ajuda': return fail(M.help, { meta: true });
      case 'reiniciar': return { state: newGame(world), result: { ok: true, restart: true, text: [], meta: true } };
      case 'inventario': {
        const inv = Object.keys(world.items).filter(id => state.items[id] === INV);
        return fail(inv.length ? fill(M.inventory, { list: listJoin(inv.map(id => world.items[id].name), M.and) }) : M.inventoryEmpty, { meta: true });
      }
      case 'olhar': {
        const d = describeLocation(world, state);
        return fail(null, { meta: true, title: d.title, text: d.text });
      }
    }

    const draft = clone(state);
    const out = [];
    const ctx = { art: null };

    // Auto-completar o "com o quê": se só existe uma regra possível para este
    // objeto com um segundo item visível, usamos esse item.
    const plainMatch = world.rules.some(r => ruleMatches(r, intent, state) &&
      (r.else != null || test(world, state, r.when)));
    if (intent.object && !intent.with && !plainMatch) {
      const cands = new Set();
      for (const r of world.rules) {
        if (r.on || !r.with || !asArray(r.verb).includes(intent.verb)) continue;
        if (r.at && r.at !== state.location) continue;
        let other = null;
        if (asArray(r.object).includes(intent.object)) other = r.with;
        else if (r.symmetric !== false && r.with === intent.object && !Array.isArray(r.object)) other = r.object;
        if (other && isPresent(world, state, other)) cands.add(other);
      }
      if (cands.size === 1) intent = Object.assign({}, intent, { with: [...cands][0] });
    }

    // 1) Regras da aventura, na ordem declarada.
    for (const r of world.rules) {
      if (!ruleMatches(r, intent, state)) continue;
      if (r.once && state.fired[r.id]) continue;
      if (!test(world, state, r.when)) {
        if (r.else != null) return fail(pickText(world, state, r.else));
        continue;
      }
      if (r.text) out.push(pickText(world, state, r.text));
      if (r.once) draft.fired[r.id] = true;
      applyEffects(world, draft, r.do, out, ctx, 0);
      return commit(world, state, draft, out, ctx);
    }

    // 2) Verbos embutidos.
    const it = intent.object ? world.items[intent.object] : null;
    switch (intent.verb) {
      case 'ir': {
        if (!intent.dir) return fail(M.where);
        const loc = world.locations[state.location];
        const ex = exitOf(loc, intent.dir);
        if (!ex || (ex.hidden && !test(world, state, ex.when))) return fail(loc.noExit || M.noExit);
        if (!test(world, state, ex.when)) return fail(pickText(world, state, ex.else) || M.exitBlocked);
        if (ex.text) out.push(ex.text);
        moveTo(world, draft, ex.to, out, ctx, 0);
        return commit(world, state, draft, out, ctx);
      }
      case 'examinar': {
        if (!it) return fail(fill(M.needObject, { verb: 'examinar' }));
        const t = pickText(world, state, it.description) || M.noSpecial;
        return fail(t, { examined: intent.object, neutral: true });
      }
      case 'pegar': {
        if (intent.all) {
          const ids = visibleItems(world, state).filter(id => state.items[id] === state.location && world.items[id].portable);
          if (!ids.length) return fail(M.takenAllNone);
          for (const id of ids) { draft.items[id] = INV; out.push(fill(M.taken, { item: world.items[id].name })); }
          return commit(world, state, draft, out, ctx);
        }
        if (!it) return fail(fill(M.needObject, { verb: 'pegar' }));
        if (state.items[intent.object] === INV) return fail(M.alreadyHave);
        if (!it.portable) return fail(it.cantTake || M.cantTake);
        draft.items[intent.object] = INV;
        out.push(fill(M.taken, { item: it.name }));
        return commit(world, state, draft, out, ctx);
      }
      case 'largar': {
        if (!it) return fail(fill(M.needObject, { verb: 'largar' }));
        if (state.items[intent.object] !== INV) return fail(M.notCarrying);
        draft.items[intent.object] = state.location;
        out.push(fill(M.dropped, { item: it.name }));
        return commit(world, state, draft, out, ctx);
      }
      case 'esperar': {
        out.push(M.wait);
        return commit(world, state, draft, out, ctx);
      }
      case 'usar':
        if (!it) return fail(fill(M.needObject, { verb: 'usar' }));
        return fail(M.cantUse);
    }

    // 3) Resposta padrão: não revela nada.
    if (!it && !intent.all && intent.verb !== 'esperar') {
      const anyRule = world.rules.some(r => !r.on && !r.object && asArray(r.verb).includes(intent.verb));
      if (!anyRule) return fail(fill(M.needObject, { verb: intent.verb }));
    }
    const fb = (world.messages.fallback || {})[intent.verb];
    return fail(fb || M.nothingHappens);
  }

  function moveTo(world, draft, to, out, ctx, depth) {
    draft.location = to;
    const first = !draft.visited[to];
    draft.visited[to] = true;
    const d = describeLocation(world, draft);
    ctx.title = d.title;
    out.push(...d.text);
    ctx.moved = true;
    fireEnter(world, draft, out, ctx, depth, first);
  }

  function fireEnter(world, draft, out, ctx, depth) {
    if (depth > 8) throw new Error('Gatilhos de entrada em laço (profundidade > 8)');
    for (const r of world.rules) {
      if (r.on !== 'enter') continue;
      if (r.at && r.at !== draft.location) continue;
      if (r.once && draft.fired[r.id]) continue;
      if (!test(world, draft, r.when)) continue;
      if (r.once) draft.fired[r.id] = true;
      if (r.text) out.push(pickText(world, draft, r.text));
      applyEffects(world, draft, r.do, out, ctx, depth + 1);
      if (draft.ending) return;
    }
  }

  function applyEffects(world, draft, effects, out, ctx, depth) {
    for (const e of asArray(effects)) {
      if (draft.ending) return;
      if (e.set) Object.assign(draft.flags, e.set);
      if (e.move) for (const [id, to] of Object.entries(e.move)) draft.items[id] = to === HERE ? draft.location : to;
      if (e.consume) for (const id of asArray(e.consume)) draft.items[id] = CONSUMED;
      if (e.take) for (const id of asArray(e.take)) draft.items[id] = INV;
      if (e.say) out.push(e.say);
      if (e.art) ctx.art = e.art;
      if (e.goto) moveTo(world, draft, e.goto, out, ctx, depth + 1);
      if (e.end) {
        draft.ending = e.end;
        const en = world.endings[e.end];
        ctx.ending = e.end;
        out.push(en.text);
      }
    }
  }

  function commit(world, before, draft, out, ctx) {
    draft.turn = before.turn + 1;
    const probs = checkInvariants(world, draft);
    if (probs.length) {
      // Defeito de conteúdo ou de motor: recusa a transição inteira.
      return { state: before, result: { ok: false, text: ['[ERRO INTERNO] ' + probs.join('; ')], internalError: true } };
    }
    const result = { ok: true, text: out.filter(Boolean) };
    if (ctx.title) result.title = ctx.title;
    if (ctx.art) result.art = ctx.art;
    if (ctx.ending) { result.ending = ctx.ending; result.title = world.endings[ctx.ending].title; }
    if (ctx.moved) result.moved = true;
    return { state: draft, result };
  }

  // ------------------------------------------------------------ invariantes

  function checkInvariants(world, s) {
    const p = [];
    if (!world.locations[s.location]) p.push(`local atual inexistente "${s.location}"`);
    const ids = Object.keys(world.items);
    for (const id of ids) {
      const w = s.items[id];
      if (w === undefined) p.push(`item "${id}" sem posição`);
      else if (!world.locations[w] && !SPECIAL_PLACES.includes(w)) p.push(`item "${id}" em lugar inválido "${w}"`);
      if (world.items[id].consumable === false && w === CONSUMED) p.push(`item "${id}" não consumível foi consumido`);
    }
    for (const id of Object.keys(s.items)) if (!world.items[id]) p.push(`item desconhecido no estado "${id}"`);
    for (const f of Object.keys(s.flags)) if (!(f in world.flags)) p.push(`flag desconhecida no estado "${f}"`);
    if (s.ending != null && !world.endings[s.ending]) p.push(`final inexistente "${s.ending}"`);
    if (!Number.isInteger(s.turn) || s.turn < 0) p.push('contador de turnos inválido');
    return p;
  }

  // ------------------------------------------------------------ passo de jogo

  function newSession() { return { pending: null, lastObject: null }; }

  /**
   * Dicas em níveis: a primeira dica da lista cujo `when` vale é a do momento.
   * Pedir de novo a mesma sobe um nível (vago, claro, resposta). O nível vive
   * na sessão, não no estado: dica não muda o jogo nem o save.
   */
  function hint(world, state, session) {
    const M = world.messages;
    const h = state.ending ? null : (world.hints || []).find(x => test(world, state, x.when));
    if (!h) return { state, session, result: { ok: false, meta: true, text: [M.noHint] } };
    const prev = session.hint && session.hint.id === h.id ? session.hint.level : -1;
    const level = Math.min(prev + 1, h.text.length - 1);
    return {
      state,
      session: Object.assign({}, session, { hint: { id: h.id, level } }),
      result: { ok: false, meta: true, hint: level, text: [h.text[level]] }
    };
  }

  /**
   * Um comando de texto completo: parse + esclarecimento + execução.
   * Comandos separados por "." ou ";" são executados em sequência; o primeiro
   * que falhar interrompe os seguintes.
   */
  function step(world, state, session, text) {
    const parts = String(text).split(/[.;]+/).map(x => x.trim()).filter(Boolean);
    if (!parts.length) parts.push('');
    let st = state;
    let ses = Object.assign({}, session || newSession());
    const results = [];
    for (const part of parts) {
      const r = stepOne(world, st, ses, part);
      st = r.state; ses = r.session; results.push(r.result);
      if (!r.result.ok && !r.result.meta && !r.result.neutral) break;
    }
    const merged = results.length === 1 ? results[0] : {
      ok: results.every(r => r.ok || r.meta || r.neutral),
      text: [].concat(...results.map(r => r.text)),
      title: results.map(r => r.title).filter(Boolean).pop(),
      art: results.map(r => r.art).filter(Boolean).pop(),
      ending: results.map(r => r.ending).filter(Boolean).pop(),
      restart: results.some(r => r.restart)
    };
    return { state: st, session: ses, result: merged };
  }

  function stepOne(world, state, session, text) {
    let parsed = null;
    // Resposta a "Qual deles?"
    if (session.pending) {
      const pend = session.pending;
      session = Object.assign({}, session, { pending: null });
      const toks = splitPhrases(words(text), world._lex).direct;
      const opts = pend.ids.filter(id => isPresent(world, state, id));
      const scored = opts.map(id => ({ id, sc: scoreItem(world.items[id], toks), adj: toks.filter(t => world.items[id]._adjs.has(t)).length }));
      const byAdj = scored.filter(x => x.adj > 0);
      const pick = byAdj.length === 1 ? byAdj : scored.filter(x => x.sc >= 0).length === 1 ? scored.filter(x => x.sc >= 0) : [];
      if (pick.length === 1) {
        parsed = Object.assign({}, pend.intent, { [pend.slot]: pick[0].id });
        // Se o outro slot também era ambíguo, o parser original já parou antes.
      }
    }
    if (!parsed) parsed = parse(world, state, text, session);

    if (parsed.kind === 'error') return { state, session, result: { ok: false, text: [parsed.msg] } };
    if (parsed.kind === 'clarify') {
      const names = parsed.ids.map(id => world.items[id].name);
      return {
        state,
        session: Object.assign({}, session, { pending: { slot: parsed.slot, ids: parsed.ids, intent: parsed.intent } }),
        result: { ok: false, clarify: true, text: [fill(world.messages.ambiguous, { list: listJoin(names, world.messages.or) })] }
      };
    }
    const intent = parsed;
    if (intent.verb === 'dica') return hint(world, state, session);
    const { state: next, result } = execute(world, state, intent);
    const ses = Object.assign({}, session);
    if (intent.object) ses.lastObject = intent.object;
    if (result.restart) return { state: next, session: newSession(), result };
    return { state: next, session: ses, result };
  }

  // ------------------------------------------------------------ cliques
  //
  // Camada de botões para quem nunca jogou adventure: a UI monta o comando
  // de texto a partir de cliques e o manda pelo mesmo parser. Aqui só se
  // calcula o que dá para clicar e qual frase o parser entende como cada item.

  // Verbos que podem virar botão. cmd = início do comando com objeto;
  // bare = comando sem objeto; two = preposição do segundo objeto;
  // only = botão que não pede objeto.
  const PAD_VERBS = {
    olhar: { label: 'Olhar', cmd: 'examinar', bare: 'olhar', verb: 'examinar' },
    pegar: { label: 'Pegar', cmd: 'pegar' },
    usar: { label: 'Usar', cmd: 'usar', two: 'com' },
    falar: { label: 'Falar', cmd: 'falar com' },
    dar: { label: 'Dar', cmd: 'dar', two: 'para' },
    abrir: { label: 'Abrir', cmd: 'abrir' },
    empurrar: { label: 'Empurrar', cmd: 'empurrar' },
    puxar: { label: 'Puxar', cmd: 'puxar' },
    ouvir: { label: 'Ouvir', cmd: 'ouvir', bare: 'ouvir' },
    tocar: { label: 'Tocar', cmd: 'tocar' },
    cheirar: { label: 'Cheirar', cmd: 'cheirar', bare: 'cheirar' },
    comer: { label: 'Comer', cmd: 'comer' },
    beber: { label: 'Beber', cmd: 'beber' },
    esperar: { label: 'Esperar', bare: 'esperar', only: true },
    dica: { label: 'Dica', bare: 'dica', only: true },
    ajuda: { label: 'Ajuda', bare: 'ajuda', only: true }
  };
  const PAD_DEFAULT = ['olhar', 'pegar', 'usar', 'falar'];
  const GO_WORD = { dentro: 'entrar', fora: 'sair', cima: 'subir', baixo: 'descer' };

  /** Definição de um verbo de botão: a da aventura (ui.padVerbs) ou a padrão. */
  function padSpec(world, id) {
    const own = world.ui && world.ui.padVerbs;
    return (own && own[id]) || PAD_VERBS[id];
  }

  /**
   * Verbos de botão desta aventura ([] = sem camada de botões). Com o estado
   * `s`, o local pode trocar a lista (`locations.x.verbs`: lista, ou variantes `{ when, verbs }`).
   */
  function padVerbs(world, s) {
    const b = world.ui && world.ui.buttons;
    if (!b) return [];
    let here = s && world.locations[s.location].verbs;
    // Variantes: [{ when, verbs }], a primeira que valer.
    if (here && here.length && typeof here[0] === 'object') {
      const v = here.find(x => test(world, s, x.when));
      here = v ? v.verbs : null;
    }
    return (here || (Array.isArray(b) ? b : PAD_DEFAULT)).filter(v => padSpec(world, v));
  }

  /**
   * Toda ação que dá para montar só clicando, no estado `s`, como intenção
   * pronta (sem passar pelo texto: funciona em qualquer língua).
   */
  function padIntents(world, s) {
    const verbs = padVerbs(world, s);
    const c = clickables(world, s);
    const things = c.here.concat(c.held);
    const out = c.exits.map(x => x.intent);
    const I = (verb, object, w) => ({ kind: 'intent', verb, object: object || null, with: w || null });
    for (const x of c.acts) out.push(I(x.act, x.id));
    for (const id of verbs) {
      const v = padSpec(world, id);
      const canon = v.verb || id;
      if (v.bare) out.push({ kind: 'intent', verb: v.bareVerb || id });
      if (v.only) continue;
      for (const a of things) {
        out.push(I(canon, a.id));
        if (v.two) for (const b of things) if (b.id !== a.id) out.push(I(canon, a.id, b.id));
      }
    }
    if (verbs.length && !verbs.includes('olhar')) for (const a of things) out.push(I('examinar', a.id));
    return out;
  }

  /** Executa uma intenção já resolvida (clique), como o texto faria. */
  function stepIntent(world, state, session, intent) {
    session = Object.assign({}, session || newSession(), { pending: null });
    if (intent.verb === 'dica') return hint(world, state, session);
    const { state: next, result } = execute(world, state, intent);
    const ses = Object.assign({}, session);
    if (intent.object) ses.lastObject = intent.object;
    if (result.restart) return { state: next, session: newSession(), result };
    return { state: next, session: ses, result };
  }

  const ARTICLE = /^(o|a|os|as|um|uma|uns|umas)\s+/i;

  /** Menor frase ("chave", "chave pequena") que o parser resolve só para `id` agora. */
  function nounPhrase(world, s, id) {
    const it = world.items[id];
    const adjs = (it.adjectives || []).map(normalize).filter(Boolean);
    const tries = [];
    for (const nw of it._nouns) {
      const n = nw.join(' ');
      tries.push(n);
      for (const a of adjs) tries.push(n + ' ' + a);
      if (adjs.length > 1) tries.push(n + ' ' + adjs.join(' '));
    }
    for (const t of tries) {
      const r = resolve(world, s, words(t), null, null);
      if (r.kind === 'item' && r.id === id) return t;
    }
    return null;
  }

  function itemLabel(it) {
    if (it.label) return it.label;
    return String(it.name).replace(ARTICLE, '');
  }

  /**
   * O que a camada de botões mostra agora:
   * { here: [{id,label,phrase}], held: [...], exits: [{dir,to,label}],
   *   acts: [{id,label,act}] }.
   * Item com `act: verbo` vira botão de ação: um toque já executa o verbo nele.
   * Item com `clickable: false` fica de fora (cenário puro).
   */
  function clickables(world, s) {
    const out = { here: [], held: [], exits: [], acts: [] };
    if (s.ending) return out;
    for (const id of visibleItems(world, s)) {
      const it = world.items[id];
      if (it.clickable === false) continue;
      if (it.act) { out.acts.push({ id, label: itemLabel(it), act: it.act }); continue; }
      // Sem campo de texto (ui.input: false) ninguém digita: não precisa de frase.
      const phrase = nounPhrase(world, s, id) || (world.ui && world.ui.input === false ? itemLabel(it) : null);
      if (!phrase) continue;
      const x = { id, label: itemLabel(it), phrase };
      if (it.tap) x.tap = it.tap;
      (s.items[id] === INV ? out.held : out.here).push(x);
    }
    const loc = world.locations[s.location];
    const dests = new Set();
    for (const dir of openExits(world, s)) {
      const to = exitOf(loc, dir).to;
      if (dests.has(to)) continue;
      dests.add(to);
      const known = s.visited[to] && world.locations[to];
      const ex = exitOf(loc, dir);
      out.exits.push({ dir, to, label: ex.label || (known ? known.name : (world.messages.dirNames[dir] || dir)), cmd: GO_WORD[dir] || 'ir ' + dir, intent: { kind: 'intent', verb: 'ir', dir } });
    }
    return out;
  }

  // ------------------------------------------------------------ saves

  function serialize(world, state) {
    const body = stable(state);
    return JSON.stringify({
      format: SAVE_FORMAT,
      engine: ENGINE_VERSION,
      schemaVersion: SAVE_SCHEMA,
      gameId: world.meta.id,
      contentVersion: world.meta.version,
      checksum: checksum(body),
      state
    });
  }

  /** Nunca devolve estado parcial: ou { ok:true, state } ou { ok:false, error }. */
  function load(world, text) {
    let data;
    try { data = JSON.parse(text); } catch (e) { return { ok: false, error: 'save ilegível' }; }
    if (!data || data.format !== SAVE_FORMAT) return { ok: false, error: 'formato de save desconhecido' };
    if (data.schemaVersion !== SAVE_SCHEMA) return { ok: false, error: `versão de save ${data.schemaVersion} não suportada` };
    if (data.gameId !== world.meta.id) return { ok: false, error: 'save de outra aventura' };
    if (data.contentVersion !== world.meta.version) return { ok: false, error: `save da versão ${data.contentVersion}; aventura está na ${world.meta.version}` };
    const s = data.state;
    if (!s || typeof s !== 'object') return { ok: false, error: 'save sem estado' };
    if (checksum(stable(s)) !== data.checksum) return { ok: false, error: 'save corrompido (checksum)' };
    for (const k of ['location', 'items', 'flags', 'visited', 'fired', 'turn']) {
      if (!(k in s)) return { ok: false, error: `save sem "${k}"` };
    }
    const probs = checkInvariants(world, s);
    if (probs.length) return { ok: false, error: 'save inconsistente: ' + probs.join('; ') };
    return { ok: true, state: clone(s) };
  }

  // ------------------------------------------------------------ exploração

  /**
   * Todas as intenções que fazem sentido tentar num estado (para a busca
   * exaustiva dos testes). Não inclui meta-verbos.
   */
  function candidateIntents(world, s, opts) {
    const drop = !opts || opts.drop !== false;
    // Só intenções que podem fazer diferença: as que alguma regra reconhece,
    // pegar/largar e as saídas. O resto cai em respostas que não mudam nada.
    const list = [];
    const seen = new Set();
    const vis = new Set(visibleItems(world, s));
    const add = it => {
      if (it.object && !vis.has(it.object)) return;
      if (it.with && !vis.has(it.with)) return;
      const k = stable(it);
      if (!seen.has(k)) { seen.add(k); list.push(it); }
    };
    for (const d of Object.keys(world.locations[s.location].exits || {})) add({ verb: 'ir', dir: d });
    for (const id of vis) { add({ verb: 'pegar', object: id }); if (drop) add({ verb: 'largar', object: id }); }
    for (const r of world.rules) {
      if (r.on) continue;
      for (const v of asArray(r.verb)) {
        if (r.literal != null) { add({ verb: v, literal: normalize(r.literal).replace(/ /g, '') }); continue; }
        for (const o of (r.object ? asArray(r.object) : [null])) {
          add({ verb: v, object: o, with: null });
          if (r.with) {
            add({ verb: v, object: o, with: r.with });
            if (r.symmetric !== false) add({ verb: v, object: r.with, with: o });
          }
        }
      }
    }
    add({ verb: 'esperar' });
    return list;
  }

  /**
   * Busca em largura sobre todos os estados alcançáveis.
   * Devolve finais alcançados, estados sem saída (softlocks) e violações.
   */
  function explore(world, opts) {
    const limit = (opts && opts.limit) || 200000;
    const start = newGame(world);
    const key = st => stable(Object.assign({}, st, { turn: 0 }));
    const seen = new Map();
    const edges = new Map();
    const queue = [start];
    seen.set(key(start), start);
    const violations = [];
    const endings = new Set();
    let truncated = false;
    while (queue.length) {
      const s = queue.shift();
      const k = key(s);
      const outs = [];
      if (s.ending) { endings.add(s.ending); edges.set(k, outs); continue; }
      for (const intent of candidateIntents(world, s, opts)) {
        let r;
        try { r = execute(world, s, intent); } catch (e) { violations.push({ state: s, intent, error: e.message }); continue; }
        if (r.result.internalError) violations.push({ state: s, intent, error: r.result.text.join(' ') });
        if (!r.result.ok) {
          if (r.state !== s) violations.push({ state: s, intent, error: 'falha alterou o estado' });
          continue;
        }
        const nk = key(r.state);
        outs.push(nk);
        if (!seen.has(nk)) {
          if (seen.size >= limit) { truncated = true; continue; }
          seen.set(nk, r.state);
          queue.push(r.state);
        }
      }
      edges.set(k, outs);
    }
    // Quem consegue chegar a um final? (busca reversa)
    const rev = new Map();
    for (const [a, outs] of edges) for (const b of outs) { if (!rev.has(b)) rev.set(b, []); rev.get(b).push(a); }
    const good = new Set();
    const stack = [];
    for (const [k, st] of seen) if (st.ending) { good.add(k); stack.push(k); }
    while (stack.length) {
      const k = stack.pop();
      for (const p of rev.get(k) || []) if (!good.has(p)) { good.add(p); stack.push(p); }
    }
    const softlocks = [];
    for (const [k, st] of seen) if (!good.has(k)) softlocks.push(st);
    const missingEndings = Object.keys(world.endings).filter(e => !endings.has(e));
    return { states: seen.size, endings: [...endings], missingEndings, softlocks, violations, truncated, dropRisks: dropRisks(world) };
  }

  /**
   * Busca exaustiva só com cliques: cada aresta é um comando que a camada de
   * botões consegue montar, executado pelo parser como se fosse digitado.
   * Garante que quem nunca digita chega a todos os finais e nunca fica preso.
   */
  function exploreClicks(world, opts) {
    const limit = (opts && opts.limit) || 100000;
    const key = st => stable(Object.assign({}, st, { turn: 0 }));
    const start = newGame(world);
    const seen = new Map([[key(start), start]]);
    const edges = new Map();
    const queue = [start];
    const endings = new Set();
    let truncated = false;
    while (queue.length) {
      const s = queue.shift();
      const k = key(s);
      const outs = [];
      edges.set(k, outs);
      if (s.ending) { endings.add(s.ending); continue; }
      for (const intent of padIntents(world, s)) {
        const r = stepIntent(world, s, newSession(), intent);
        if (!r.result.ok || r.state === s) continue;
        const nk = key(r.state);
        if (nk === k) continue;
        outs.push(nk);
        if (!seen.has(nk)) {
          if (seen.size >= limit) { truncated = true; continue; }
          seen.set(nk, r.state);
          queue.push(r.state);
        }
      }
    }
    const rev = new Map();
    for (const [a, outs] of edges) for (const b of outs) { if (!rev.has(b)) rev.set(b, []); rev.get(b).push(a); }
    const good = new Set();
    const stack = [];
    for (const [k, st] of seen) if (st.ending) { good.add(k); stack.push(k); }
    while (stack.length) {
      const k = stack.pop();
      for (const p of rev.get(k) || []) if (!good.has(p)) { good.add(p); stack.push(p); }
    }
    const softlocks = [];
    for (const [k, st] of seen) if (!good.has(k)) softlocks.push(st);
    const missingEndings = Object.keys(world.endings).filter(e => !endings.has(e));
    return { states: seen.size, endings: [...endings], missingEndings, softlocks, truncated };
  }

  /**
   * Com a busca sem "largar" (opts.drop = false), largar só cria softlock se
   * voltar a algum lugar depender de carregar um item. Estes são os itens que
   * aparecem em condição "has" de saída e que o jogador consegue largar.
   */
  function dropRisks(world) {
    const needed = new Set();
    const walk = c => {
      if (c == null) return;
      if (Array.isArray(c)) return c.forEach(walk);
      if (c.has) needed.add(c.has);
      if (c.all) walk(c.all);
      if (c.any) asArray(c.any).forEach(walk);
    };
    for (const loc of Object.values(world.locations)) {
      for (const d of Object.keys(loc.exits || {})) walk(exitOf(loc, d).when);
    }
    const refused = id => world.rules.some(r => !r.on && asArray(r.verb).includes('largar') &&
      asArray(r.object).includes(id) && !r.when && !asArray(r.do).length);
    return [...needed].filter(id => world.items[id].portable && !refused(id));
  }

  // ------------------------------------------------------------ duas línguas

  const LANG_FREE = new Set(['nouns', 'adjectives', 'aliases', 'messages', 'lexicon', 'langs', 'note', 'search', 'language', 'langLabel', 'langName', 'labels', 'joins', 'cmd', 'bare']);
  const LANG_TEXT = new Set(['name', 'description', 'text', 'else', 'label', 'title', 'say', 'moreLabel', 'aloneLabel']);

  /**
   * Duas versões da mesma aventura precisam ter exatamente o mesmo mundo: só o
   * texto muda. É isso que permite trocar de língua no meio da partida com um
   * save só. Devolve a lista de diferenças ([] = combinam).
   */
  function compareLanguages(a, b) {
    const out = [];
    const walk = (x, y, path, key) => {
      if (LANG_FREE.has(key)) return;
      const tx = x === null ? 'null' : Array.isArray(x) ? 'list' : typeof x;
      const ty = y === null ? 'null' : Array.isArray(y) ? 'list' : typeof y;
      if (tx !== ty) { out.push(`${path}: ${tx} numa língua, ${ty} na outra`); return; }
      if (tx === 'list') {
        if (x.length !== y.length) { out.push(`${path}: ${x.length} entradas numa língua, ${y.length} na outra`); return; }
        x.forEach((v, i) => walk(v, y[i], `${path}[${i}]`, LANG_TEXT.has(key) ? key : null));
      } else if (tx === 'object') {
        for (const k of new Set([...Object.keys(x), ...Object.keys(y)])) {
          if (LANG_FREE.has(k)) continue;
          if (!(k in x) || !(k in y)) { out.push(`${path}.${k}: só existe numa das línguas`); continue; }
          walk(x[k], y[k], `${path}.${k}`, k);
        }
      } else if (LANG_TEXT.has(key) && tx === 'string') {
        if (!x.trim() !== !y.trim()) out.push(`${path}: texto vazio numa das línguas`);
      } else if (x !== y) out.push(`${path}: "${x}" numa língua, "${y}" na outra`);
    };
    walk(a, b, 'aventura', null);
    return out;
  }

  return {
    ENGINE_VERSION, FORMAT, INV, NOWHERE, CONSUMED,
    normalize, validate, compile, newGame, parse, execute, step, newSession,
    serialize, load, checkInvariants, describeLocation, currentArt, visibleItems,
    explore, candidateIntents, test, stable, clickables, nounPhrase,
    PAD_VERBS, padSpec, padVerbs, compareLanguages, padIntents, stepIntent, exploreClicks
  };
});
