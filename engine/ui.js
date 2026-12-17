/*
 * Adventure Workshop — interface do navegador.
 * Só apresentação: toda regra vive em aw.js. A UI nunca mexe em flags.
 */
(function () {
  'use strict';
  const AW = window.AW;
  const data = JSON.parse(document.getElementById('aw-data').textContent);
  const world = AW.compile(data.adventure);
  const ART = data.art; // id -> data URI
  const KEY = `aw:${world.meta.id}:${world.meta.version}`;

  const $art = document.getElementById('art');
  const $log = document.getElementById('log');
  const $form = document.getElementById('cmd');
  const $input = document.getElementById('input');
  const $title = document.getElementById('title');

  document.title = world.meta.title;
  $title.textContent = world.meta.title;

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
    const maxW = $art.parentElement.clientWidth;
    const maxH = Math.max(meta.height, window.innerHeight * 0.55);
    const scale = Math.max(1, Math.floor(Math.min(maxW / meta.width, maxH / meta.height)));
    $art.style.width = meta.width * scale + 'px';
    $art.style.height = meta.height * scale + 'px';
  }
  window.addEventListener('resize', fitArt);

  // ---------------------------------------------------------------- texto

  function print(text, cls) {
    const p = document.createElement('p');
    if (cls) p.className = cls;
    p.textContent = text;
    $log.appendChild(p);
  }

  function printResult(r) {
    if (r.title) print(r.title.toUpperCase(), r.ending ? 'ending' : 'heading');
    for (const t of r.text || []) print(t);
    $log.scrollTop = $log.scrollHeight;
  }

  function describe() {
    const d = AW.describeLocation(world, state);
    printResult({ title: d.title, text: d.text });
    showArt(AW.currentArt(world, state));
  }

  // ---------------------------------------------------------------- save

  function autosave() {
    try { localStorage.setItem(KEY, AW.serialize(world, state)); } catch (e) { /* sem storage: segue o jogo */ }
  }

  function begin(fresh, hotSave) {
    $log.innerHTML = '';
    session = AW.newSession();
    let saved = null;
    if (!fresh) { try { saved = localStorage.getItem(KEY); } catch (e) { saved = null; } }
    if (!fresh && hotSave) saved = hotSave;
    if (saved) {
      const r = AW.load(world, saved);
      if (r.ok) {
        state = r.state;
        print('(Continuando de onde você parou.)', 'system');
        if (state.ending) {
          const en = world.endings[state.ending];
          printResult({ title: en.title, text: [en.text], ending: state.ending });
          showArt(AW.currentArt(world, state));
          return;
        }
        describe();
        return;
      }
      print(`(Não foi possível retomar o jogo salvo: ${r.error}. Começando do zero.)`, 'system');
    }
    state = AW.newGame(world);
    if (world.intro) {
      if (world.intro.art) showArt(world.intro.art);
      print(world.intro.text);
    }
    describe();
    autosave();
  }

  // ---------------------------------------------------------------- entrada

  function submit(text) {
    print('> ' + text, 'echo');
    const n = AW.normalize(text);

    if (confirmRestart) {
      confirmRestart = false;
      if (['sim', 's', 'yes', 'y'].includes(n)) { try { localStorage.removeItem(KEY); } catch (e) { /* ok */ } begin(true); return; }
      print('Certo, seguimos.');
      return;
    }

    const p = AW.parse(world, state, text, session);
    if (p.kind === 'intent' && p.verb === 'reiniciar') {
      if (state.ending) { try { localStorage.removeItem(KEY); } catch (e) { /* ok */ } begin(true); return; }
      confirmRestart = true;
      print('Isso apaga todo o progresso. Tem certeza? (SIM / NÃO)');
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
    const text = $input.value.trim();
    $input.value = '';
    if (!text) return;
    history.push(text);
    hpos = history.length;
    submit(text);
  });

  $input.addEventListener('keydown', ev => {
    if (ev.key === 'ArrowUp' && hpos > 0) { hpos--; $input.value = history[hpos]; ev.preventDefault(); }
    if (ev.key === 'ArrowDown') { hpos = Math.min(history.length, hpos + 1); $input.value = history[hpos] || ''; ev.preventDefault(); }
  });

  document.addEventListener('click', () => { if (!window.getSelection().toString()) $input.focus(); });

  // Quando publicado como página do Claude, o estado também sobrevive a recargas
  // por esse canal (localStorage pode não existir ali).
  const hot = window.claude && window.claude.hot;
  if (hot && hot.snapshot) hot.snapshot(() => ({ save: state ? AW.serialize(world, state) : null }));
  const start = d => { begin(false, d && d.save); $input.focus(); };
  if (hot && hot.ready) hot.ready(start); else start({});
})();
