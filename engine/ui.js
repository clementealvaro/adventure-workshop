/*
 * Adventure Workshop — interface do navegador.
 * Só apresentação: toda regra vive em aw.js. A UI nunca mexe em flags.
 */
(function () {
  'use strict';
  const AW = window.AW;
  const data = JSON.parse(document.getElementById('aw-data').textContent);
  // Uma aventura, uma ou mais línguas: mundos idênticos, só o texto muda. O
  // estado (e o save) é o mesmo para todas.
  const BASE_LANG = data.adventure.meta.language || 'pt-BR';
  const worlds = { [BASE_LANG]: AW.compile(data.adventure) };
  for (const [code, def] of Object.entries(data.langs || {})) worlds[code] = AW.compile(def);
  const LANGS = Object.keys(worlds);
  let lang = BASE_LANG;
  let world = worlds[lang];
  const ART = data.art; // id -> data URI
  const KEY = `aw:${world.meta.id}:${world.meta.version}`;

  const $art = document.getElementById('art');
  const $log = document.getElementById('log');
  const $form = document.getElementById('cmd');
  const $input = document.getElementById('input');
  const $title = document.getElementById('title');
  const $prompt = $form.querySelector('label');
  const $pad = document.getElementById('pad');
  const $verbs = document.getElementById('verbs');
  const $things = document.getElementById('things');

  const $langs = document.getElementById('langs');
  const LANG_KEY = `aw:${world.meta.id}:lang`;

  let UI = world.ui || {};
  const PIXEL = UI.theme !== 'livro'; // arte de pixel escala inteira; ilustração escala livre
  if (UI.theme) document.body.classList.add('theme-' + UI.theme);
  const SIDE = window.matchMedia('(orientation: landscape) and (min-width: 900px)');
  if (UI.input === false) document.body.classList.add('no-input');
  function showTitle() {
    document.title = world.meta.title;
    $title.textContent = world.meta.title;
    document.documentElement.lang = lang;
  }
  showTitle();

  let state;
  let session = AW.newSession();
  let confirmRestart = false;
  const history = [];
  let hpos = 0;

  // ---------------------------------------------------------------- arte

  function showArt(id) {
    if (!id || !ART[id]) { $art.style.visibility = 'hidden'; return; }
    if ($art.dataset.id !== id) { $art.src = ART[id]; $art.dataset.id = id; }
    $art.style.visibility = 'visible';
    fitArt();
  }

  // Escala sempre inteira: nada de pixel borrado ou esticado.
  function fitArt() {
    const id = $art.dataset.id;
    const meta = id && world.art[id];
    if (!meta) return;
    const cs = getComputedStyle($art.parentElement);
    const maxW = $art.parentElement.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    let scale;
    if (PIXEL) {
      const maxH = Math.max(meta.height, window.innerHeight * 0.55);
      scale = Math.max(1, Math.floor(Math.min(maxW / meta.width, maxH / meta.height)));
    } else if (SIDE.matches) {
      // Tela larga deitada: arte numa coluna, texto na outra.
      $art.parentElement.style.height = '';
      const maxH = $art.parentElement.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
      scale = Math.min(maxW / meta.width, maxH / meta.height, 1.5);
    } else {
      // Ilustração: cabe numa faixa fixa da tela, sem pular entre retrato e paisagem.
      const maxH = window.innerHeight * 0.38;
      scale = Math.min(maxW / meta.width, maxH / meta.height, 1.5);
      $art.parentElement.style.height = Math.round(maxH + parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom)) + 'px';
    }
    $art.style.width = Math.round(meta.width * scale) + 'px';
    $art.style.height = Math.round(meta.height * scale) + 'px';
  }

  // ---------------------------------------------------------------- texto

  function print(text, cls) {
    const p = document.createElement('p');
    if (cls) p.className = cls;
    p.textContent = text;
    $log.appendChild(p);
  }

  function printResult(r) {
    if (r.title) print(r.title.toUpperCase(), r.ending ? 'ending' : 'heading');
    for (const t of r.text || []) {
      // Livro sem campo de texto: cada linha é um parágrafo com respiro.
      for (const line of UI.input === false ? t.split('\n') : [t]) print(line, r.hint != null ? 'hint' : undefined);
    }
  }

  // ---------------------------------------------------------------- tela
  //
  // Como nos adventures de Amiga: nada de barra de rolagem. O texto sobe e o
  // antigo some pelo topo; se a resposta de um turno não cabe na tela, ela
  // para em [MAIS] e espera uma tecla (ou um toque) para mostrar o resto.
  // Linhas cortadas pela borda ficam escondidas: só aparece linha inteira.

  let turnStart = 0;   // índice do primeiro parágrafo do turno no log
  let paging = false;

  function markTurn() { turnStart = $log.children.length; }

  // Topo e base de cada linha visual do log, em coordenadas do conteúdo.
  function lineBoxes() {
    const base = $log.getBoundingClientRect().top - $log.scrollTop;
    const boxes = [];
    for (let i = 0; i < $log.children.length; i++) {
      const p = $log.children[i];
      const range = document.createRange();
      range.selectNodeContents(p);
      for (const r of range.getClientRects()) {
        if (r.height <= 0) continue;
        const top = r.top - base, bottom = r.bottom - base;
        const last = boxes[boxes.length - 1];
        if (last && Math.abs(last.top - top) < 2) { last.bottom = Math.max(last.bottom, bottom); continue; }
        boxes.push({ top, bottom, para: i });
      }
    }
    return boxes;
  }

  // Mostra a janela que começa em `top` e esconde linhas pela metade.
  function showWindow(top, boxes) {
    const h = $log.clientHeight;
    $log.scrollTop = top;
    top = $log.scrollTop;
    const vis = boxes.filter(b => b.bottom > top + 0.5 && b.top < top + h - 0.5);
    let clipTop = 0, clipBottom = 0;
    if (vis.length) {
      const first = vis.find(b => b.top >= top - 0.5);
      const lastFull = [...vis].reverse().find(b => b.bottom <= top + h + 0.5);
      if (first) clipTop = Math.max(0, first.top - top);
      if (lastFull) clipBottom = Math.max(0, top + h - lastFull.bottom);
    }
    $log.style.clipPath = (clipTop || clipBottom) ? `inset(${clipTop}px 0 ${clipBottom}px 0)` : '';
    return top;
  }

  // Onde a tela descansa: no fim do texto ou, com tela limpa a cada ação, no
  // começo dele, se couber inteiro.
  function restTop(boxes) {
    const last = boxes[boxes.length - 1];
    return UI.clearEachTurn && last && last.bottom <= $log.clientHeight ? 0 : $log.scrollHeight;
  }

  // Chamado depois de cada turno impresso (e da arte já posta no lugar).
  function present() {
    const boxes = lineBoxes();
    const h = $log.clientHeight;
    const startBox = boxes.find(b => b.para >= turnStart);
    const start = startBox ? startBox.top : $log.scrollHeight;
    const end = boxes.length ? boxes[boxes.length - 1].bottom : $log.scrollHeight;
    if (end - start <= h) { setPaging(false); showWindow(restTop(boxes), boxes); armCurtain(); return; }
    setPaging(true); // com ui.fullPage os botões saem e a página cresce: medir só depois
    showWindow(start, boxes);
  }

  function more() {
    const boxes = lineBoxes();
    const top = $log.scrollTop, h = $log.clientHeight;
    // Próxima página começa na primeira linha que não coube inteira.
    const next = boxes.find(b => b.bottom > top + h + 0.5);
    const end = boxes.length ? boxes[boxes.length - 1].bottom : $log.scrollHeight;
    if (UI.fullPage) setPaging(false); // a última página precisa caber com os botões de volta
    const fits = !next || end - next.top <= $log.clientHeight;
    if (UI.fullPage && !fits) setPaging(true);
    if (fits) { setPaging(false); showWindow($log.scrollHeight, boxes); armCurtain(); return; }
    showWindow(next.top, boxes);
  }

  function setPaging(on) {
    paging = on;
    $input.readOnly = on;
    $prompt.textContent = on ? (UI.moreLabel || '[MAIS]') : '>';
    $form.classList.toggle('more', on);
    $pad.classList.toggle('wait', on);
    $pad.classList.toggle('away', on && !!UI.fullPage);
  }

  function refit() {
    if (paging) { const b = lineBoxes(); const t = $log.scrollTop; showWindow(t, b); }
    else { const b = lineBoxes(); showWindow(restTop(b), b); }
  }
  window.addEventListener('resize', () => { fitArt(); refit(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(refit);

  function describe() {
    const d = AW.describeLocation(world, state);
    printResult({ title: d.title, text: d.text });
    showArt(AW.currentArt(world, state));
  }


  // ---------------------------------------------------------------- botões
  //
  // Camada opcional (adventure.json: "ui": { "buttons": true } ou uma lista
  // de verbos). Cliques só montam um comando de texto, que passa pelo mesmo
  // parser e aparece ecoado no log: quem clica aprende a digitar de graça.

  const spec = id => AW.padSpec(world, id);
  const usePad = AW.padVerbs(world).length > 0;
  let sel = { verb: null, obj: null };

  function button(label, cls, onClick) {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = label;
    if (cls) b.className = cls;
    b.addEventListener('click', ev => {
      if (paging) return; // o clique sobe até o documento e vira [MAIS]
      ev.stopPropagation();
      onClick();
    });
    return b;
  }

  const LABEL_ECHO = UI.echo === 'label'; // igual em todas as línguas
  const vLabel = id => (UI.labels && UI.labels[id]) || spec(id).label;
  const joinOf = id => (UI.joins || {})[id] || { usar: ' + ', dar: ' → ' }[id] || ' + ';

  function sentence() {
    if (!sel.verb) return '';
    const v = spec(sel.verb);
    let t = vLabel(sel.verb);
    if (sel.obj) t += ' ' + sel.obj.label + (LABEL_ECHO ? joinOf(sel.verb).trimEnd() : ' ' + v.two) + '…';
    else t += '…';
    return t;
  }

  function renderPad() {
    if (!usePad) return;
    $pad.hidden = false;
    $verbs.innerHTML = '';
    $things.innerHTML = '';
    $langs.hidden = LANGS.length < 2 || picking;
    if (picking) return renderPick();
    if (curtain) { refit(); return; }
    for (const id of state ? AW.padVerbs(world, state) : []) {
      const b = button(vLabel(id), sel.verb === id ? 'on' : '', () => clickVerb(id));
      $verbs.appendChild(b);
    }
    const c = state ? AW.clickables(world, state) : { here: [], held: [], exits: [], acts: [] };
    if (sel.obj) $things.appendChild(button(UI.aloneLabel || '✓ só isso', 'alone', () => runAlone()));
    for (const x of c.here) $things.appendChild(button(x.label, sel.obj && sel.obj.id === x.id ? 'on' : '', () => clickThing(x)));
    for (const x of c.held) $things.appendChild(button(x.label, 'held' + (sel.obj && sel.obj.id === x.id ? ' on' : ''), () => clickThing(x)));
    for (const x of c.exits) $things.appendChild(button(x.label, 'exit', () => run(x.intent, LABEL_ECHO ? '→ ' + x.label : x.cmd)));
    for (const x of c.acts) $things.appendChild(button(x.label, 'act', () => runAct(x)));
    if (state && state.ending && UI.input === false) {
      $things.appendChild(button(world.messages.uiRestart || 'Recomeçar', 'act', () => {
        try { localStorage.removeItem(KEY); } catch (e) { /* ok */ }
        begin(true);
      }));
    }
    $input.placeholder = sentence();
    refit();
  }

  const I = (verb, a, b) => ({ kind: 'intent', verb, object: a ? a.id : null, with: b ? b.id : null });
  const canon = id => spec(id).verb || id;

  function echoFor(id, a, b) {
    const v = spec(id);
    if (LABEL_ECHO) {
      let t = vLabel(id);
      if (a) t += (v.sep || ' ') + a.label;
      if (b) t += joinOf(id) + b.label;
      return t;
    }
    if (!a) return v.bare;
    return v.cmd + ' ' + a.phrase + (b ? ` ${v.two} ${b.phrase}` : '');
  }

  function runAlone() {
    const id = sel.verb, a = sel.obj;
    run(I(canon(id), a), echoFor(id, a));
  }

  function clickVerb(id) {
    const v = spec(id);
    if (v.only) return run({ kind: 'intent', verb: id }, echoFor(id));
    if (sel.verb === id) {
      // Segundo clique no mesmo verbo: ação sem objeto ("olhar", "usar X").
      if (sel.obj) return runAlone();
      if (v.bare) return run({ kind: 'intent', verb: id }, echoFor(id));
      sel = { verb: null, obj: null };
    } else sel = { verb: id, obj: null };
    renderPad();
  }

  function clickThing(x) {
    const id = sel.verb || (x.tap && AW.padVerbs(world, state).includes(x.tap) ? x.tap : 'olhar');
    const v = spec(id);
    if (v.two && !sel.obj) {
      // Se a ação já faz sentido com um objeto só ("usar vassoura"), faz.
      const alone = AW.execute(world, state, I(canon(id), x));
      if (alone.result.ok) return run(I(canon(id), x), echoFor(id, x));
      sel = { verb: id, obj: x }; renderPad(); return;
    }
    if (v.two) {
      if (sel.obj.id === x.id) return runAlone();
      return run(I(canon(id), sel.obj, x), echoFor(id, sel.obj, x));
    }
    run(I(canon(id), x), echoFor(id, x));
  }

  const runAct = x => run(I(x.act, { id: x.id }), '→ ' + x.label);

  function run(intent, echo) {
    sel = { verb: null, obj: null };
    confirmRestart = false;
    $input.value = '';
    startTurn(echo);
    last = { state, session, intent };
    const from = state.location;
    const r = AW.stepIntent(world, state, session, intent);
    state = r.state;
    session = r.session;
    printResult(r.result);
    showArt(r.result.art || AW.currentArt(world, state));
    if (r.result.ok) autosave();
    if (state.location !== from) dropCurtain();
    renderPad();
    present();
  }

  // ---------------------------------------------------------------- línguas
  //
  // Trocar de língua não toca no estado. Para a tela mostrar a mesma frase, o
  // último clique é refeito na outra língua a partir do estado de antes dele e
  // só o texto é aproveitado.

  let last = null;      // último clique: { state, session, intent }
  let picking = false;  // tela de escolha de língua, antes da primeira partida

  function setLang(code) {
    if (!worlds[code]) return;
    lang = code;
    world = worlds[code];
    UI = world.ui || {};
    showTitle();
    renderLangs();
    try { localStorage.setItem(LANG_KEY, code); } catch (e) { /* ok */ }
  }

  function renderLangs() {
    if (LANGS.length < 2) return;
    $langs.innerHTML = '';
    for (const code of LANGS) {
      $langs.appendChild(button(worlds[code].meta.langLabel || code, code === lang ? 'on' : '', () => switchLang(code)));
    }
  }

  function echoOf(intent) {
    if (!intent.object) {
      const v = AW.padVerbs(world, last.state).find(id => id === intent.verb);
      return v ? vLabel(v) : '';
    }
    const c = AW.clickables(world, last.state);
    const act = c.acts.find(x => x.id === intent.object);
    if (act) return '→ ' + act.label;
    const all = c.here.concat(c.held);
    const a = all.find(x => x.id === intent.object);
    const b = intent.with && all.find(x => x.id === intent.with);
    const id = AW.padVerbs(world, last.state).find(v => canon(v) === intent.verb) || 'olhar';
    return a ? echoFor(id, a, b) : '';
  }

  function switchLang(code) {
    if (code === lang) return;
    setLang(code);
    sel = { verb: null, obj: null };
    setPaging(false);
    $log.innerHTML = '';
    markTurn();
    if (last && last.intent.verb !== 'ir') {
      const echo = echoOf(last.intent);
      if (echo) print(/^→/.test(echo) ? echo : '> ' + echo, 'echo');
      printResult(AW.stepIntent(world, last.state, last.session, last.intent).result);
    } else if (state.ending) {
      const en = world.endings[state.ending];
      printResult({ title: en.title, text: [en.text], ending: state.ending });
    } else {
      const d = AW.describeLocation(world, state);
      printResult({ title: d.title, text: d.text });
    }
    renderPad();
    present();
  }

  function renderPick() {
    for (const code of LANGS) {
      $things.appendChild(button(worlds[code].meta.langName || code, 'act', () => {
        picking = false;
        setLang(code);
        begin(false, null);
      }));
    }
    refit();
  }

  // ---------------------------------------------------------------- cortina
  //
  // Local com `curtain: ms`: a tela escurece, os botões somem e só voltam
  // depois desse tempo (contado a partir da última página do texto).

  let curtain = false;
  let curtainTimer = null;

  function dropCurtain() {
    clearTimeout(curtainTimer);
    curtainTimer = null;
    curtain = !!world.locations[state.location].curtain && !state.ending;
    document.body.classList.toggle('curtain', curtain);
    document.body.classList.remove('dark', 'dim');
  }

  function armCurtain() {
    if (!curtain || paging || curtainTimer) return;
    const ms = world.locations[state.location].curtain;
    document.body.classList.add('dim');
    curtainTimer = setTimeout(() => {
      curtain = false;
      document.body.classList.remove('curtain');
      document.body.classList.add('dark');
      renderPad();
    }, ms);
  }

  // ---------------------------------------------------------------- save

  function autosave() {
    try { localStorage.setItem(KEY, AW.serialize(world, state)); } catch (e) { /* sem storage: segue o jogo */ }
  }

  function begin(fresh, hotSave) {
    $log.innerHTML = '';
    setPaging(false);
    markTurn();
    session = AW.newSession();
    let saved = null;
    if (!fresh) { try { saved = localStorage.getItem(KEY); } catch (e) { saved = null; } }
    if (!fresh && hotSave) saved = hotSave;
    if (!saved && picking) {
      state = null;
      const first = world.locations[world.start.location];
      showArt(typeof first.art === 'string' ? first.art : null);
      print(LANGS.map(c => worlds[c].meta.title).join('  ·  '), 'pick');
      renderPad(); present();
      return;
    }
    picking = false;
    last = null;
    if (saved) {
      const r = AW.load(world, saved);
      if (r.ok) {
        state = r.state;
        // Fechou o jogo durante a cortina: ao voltar, ela já se abriu.
        if (world.locations[state.location].curtain) {
          const go = AW.clickables(world, state).acts[0];
          if (go) { runAct(go); return; }
        }
        print(world.messages.uiResumed || '(Continuando de onde você parou.)', 'system');
        if (state.ending) {
          const en = world.endings[state.ending];
          printResult({ title: en.title, text: [en.text], ending: state.ending });
          showArt(AW.currentArt(world, state));
          renderPad(); present();
          return;
        }
        describe();
        renderPad(); present();
        return;
      }
      print(world.messages.uiLoadFail || `(Não foi possível retomar o jogo salvo: ${r.error}. Começando do zero.)`, 'system');
    }
    state = AW.newGame(world);
    if (world.intro) print(world.intro.text);
    describe();
    if (world.intro && world.intro.art) showArt(world.intro.art);
    renderPad(); present();
    autosave();
  }

  // ---------------------------------------------------------------- entrada

  // Tela limpa a cada ação (ui.clearEachTurn): só o que acabou de acontecer.
  function startTurn(echo) {
    if (UI.clearEachTurn) $log.innerHTML = '';
    markTurn();
    print(/^→/.test(echo) ? echo : '> ' + echo, 'echo');
  }

  function submit(text) {
    startTurn(text);
    turn(text);
    sel = { verb: null, obj: null };
    renderPad();
    present();
  }

  function turn(text) {
    last = null;
    const n = AW.normalize(text);

    if (confirmRestart) {
      confirmRestart = false;
      if ((world.messages.uiYes || ['sim', 's', 'yes', 'y']).includes(n)) { try { localStorage.removeItem(KEY); } catch (e) { /* ok */ } begin(true); return; }
      print(world.messages.uiNo || 'Certo, seguimos.');
      return;
    }

    const p = AW.parse(world, state, text, session);
    if (p.kind === 'intent' && p.verb === 'reiniciar') {
      if (state.ending) { try { localStorage.removeItem(KEY); } catch (e) { /* ok */ } begin(true); return; }
      confirmRestart = true;
      print(world.messages.uiRestartAsk || 'Isso apaga todo o progresso. Tem certeza? (SIM / NÃO)');
      return;
    }

    const r = AW.step(world, state, session, text);
    state = r.state;
    session = r.session;
    printResult(r.result);
    showArt(r.result.art || AW.currentArt(world, state));
    if (r.result.ok) autosave();
  }

  $form.addEventListener('submit', ev => {
    ev.preventDefault();
    if (paging) { more(); return; }
    const text = $input.value.trim();
    $input.value = '';
    if (!text) return;
    history.push(text);
    hpos = history.length;
    submit(text);
  });

  $input.addEventListener('keydown', ev => {
    if (paging) {
      if (!['Shift', 'Control', 'Alt', 'Meta', 'Tab'].includes(ev.key)) { ev.preventDefault(); more(); }
      return;
    }
    if (sel.verb && ev.key.length === 1) { sel = { verb: null, obj: null }; renderPad(); }
    if (ev.key === 'ArrowUp' && hpos > 0) { hpos--; $input.value = history[hpos]; ev.preventDefault(); }
    if (ev.key === 'ArrowDown') { hpos = Math.min(history.length, hpos + 1); $input.value = history[hpos] || ''; ev.preventDefault(); }
  });

  document.addEventListener('click', () => {
    if (paging) { more(); if (!usePad) $input.focus(); return; }
    if (!usePad && !window.getSelection().toString()) $input.focus();
  });
  // Teclado virtual de celular nem sempre manda keydown com campo só-leitura.
  $input.addEventListener('beforeinput', ev => { if (paging) { ev.preventDefault(); more(); } });

  // Quando publicado como página do Claude, o estado também sobrevive a recargas
  // por esse canal (localStorage pode não existir ali).
  const hot = window.claude && window.claude.hot;
  if (hot && hot.snapshot) hot.snapshot(() => ({ save: state ? AW.serialize(world, state) : null, lang: LANGS.length > 1 && !picking ? lang : null }));
  renderLangs();
  let savedLang = null;
  try { savedLang = localStorage.getItem(LANG_KEY); } catch (e) { /* ok */ }
  const start = d => {
    savedLang = (d && d.lang) || savedLang;
    if (LANGS.length > 1 && worlds[savedLang]) setLang(savedLang);
    else picking = LANGS.length > 1;
    begin(false, d && d.save); if (!usePad) $input.focus(); };
  if (hot && hot.ready) hot.ready(start); else start({});
})();
