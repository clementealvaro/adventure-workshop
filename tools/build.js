#!/usr/bin/env node
/*
 * Empacota uma aventura num único HTML offline.
 *   node tools/build.js adventures/<pasta> [--out dist] [--draft]
 *
 * Recusa o build se o validador achar erro, se faltar arte, se a arte não
 * tiver o tamanho declarado no manifesto, ou se a busca exaustiva achar final
 * inalcançável, softlock ou violação de invariante.
 * --draft permite empacotar aventura real com arte ainda não final.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const AW = require('../engine/aw.js');

const ROOT = path.join(__dirname, '..');

function pngSize(buf) {
  const sig = '89504e470d0a1a0a';
  if (buf.slice(0, 8).toString('hex') !== sig) return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

// Tamanho de um JPEG: procura o primeiro marcador SOFn.
function jpgSize(buf) {
  if (buf[0] !== 0xff || buf[1] !== 0xd8) return null;
  let i = 2;
  while (i + 9 < buf.length) {
    if (buf[i] !== 0xff) { i++; continue; }
    const m = buf[i + 1];
    const len = buf.readUInt16BE(i + 2);
    if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return { width: buf.readUInt16BE(i + 7), height: buf.readUInt16BE(i + 5) };
    i += 2 + len;
  }
  return null;
}

function build(dir, opts) {
  opts = opts || {};
  const defPath = path.join(dir, 'adventure.json');
  const def = JSON.parse(fs.readFileSync(defPath, 'utf8'));
  const problems = [];
  const warnings = [];

  for (const i of AW.validate(def)) (i.level === 'erro' ? problems : warnings).push(`${i.path}: ${i.msg}`);

  // Outras línguas da mesma aventura: { "langs": { "uk": "adventure.uk.json" } }.
  const langs = {};
  for (const [code, file] of Object.entries(def.langs || {})) {
    const other = JSON.parse(fs.readFileSync(path.join(dir, file), 'utf8'));
    for (const i of AW.validate(other)) (i.level === 'erro' ? problems : warnings).push(`${code}: ${i.path}: ${i.msg}`);
    for (const p of AW.compareLanguages(def, other)) problems.push(`${code}: ${p}`);
    langs[code] = other;
  }

  const art = {};
  for (const [id, a] of Object.entries(def.art || {})) {
    const f = path.join(dir, a.file || '');
    if (!a.file || !fs.existsSync(f)) { problems.push(`art.${id}: arquivo não encontrado (${a.file})`); continue; }
    const buf = fs.readFileSync(f);
    const isJpg = /\.jpe?g$/i.test(a.file);
    const size = isJpg ? jpgSize(buf) : pngSize(buf);
    if (!size) { problems.push(`art.${id}: não é ${isJpg ? 'JPEG' : 'PNG'}`); continue; }
    if (size.width !== a.width || size.height !== a.height) {
      problems.push(`art.${id}: imagem é ${size.width}x${size.height}, manifesto diz ${a.width}x${a.height}`);
    }
    if (def.meta && def.meta.kind === 'aventura' && a.status !== 'final' && !opts.draft) {
      problems.push(`art.${id}: status "${a.status}" (aventura real exige "final"; use --draft para rascunho)`);
    }
    art[id] = `data:image/${isJpg ? 'jpeg' : 'png'};base64,` + buf.toString('base64');
  }

  let report = null;
  if (!problems.length) {
    const world = AW.compile(def);
    const exOpts = Object.assign({ limit: opts.limit || 200000 }, (def.testing && def.testing.explore) || {});
    report = AW.explore(world, exOpts);
    if (exOpts.drop === false) {
      warnings.push('busca sem LARGAR: largar é seguro só porque nenhum item exigido por saída pode ser largado');
      for (const id of report.dropRisks) problems.push(`item "${id}" é exigido por uma saída e pode ser largado (risco de softlock)`);
    }
    if (report.truncated) warnings.push(`exploração truncada em ${report.states} estados: cobertura parcial`);
    for (const e of report.missingEndings) problems.push(`final inalcançável: ${e}`);
    if (report.softlocks.length) problems.push(`${report.softlocks.length} estado(s) sem caminho para nenhum final (softlock)`);
    for (const v of report.violations.slice(0, 10)) problems.push(`violação: ${v.error} em ${JSON.stringify(v.intent)}`);
    // Com camada de botões, a aventura tem que ser vencível só clicando.
    if (AW.padVerbs(world).length) {
      const cr = AW.exploreClicks(world, { limit: opts.limit || 100000 });
      report.clicks = cr;
      if (cr.truncated) warnings.push(`busca por cliques truncada em ${cr.states} estados`);
      for (const e of cr.missingEndings) problems.push(`final inalcançável só clicando: ${e}`);
      if (cr.softlocks.length) problems.push(`${cr.softlocks.length} estado(s) em que quem só clica fica preso`);
    }
  }

  if (problems.length) return { ok: false, problems, warnings, report };

  const read = p => fs.readFileSync(path.join(ROOT, p), 'utf8');
  const payload = JSON.stringify({ adventure: def, langs, art }).replace(/</g, '\\u003c');
  const html = read('engine/template.html')
    .replace('/*AW_VERSION*/', () => AW.ENGINE_VERSION)
    .replace('<html lang="pt-BR">', () => `<html lang="${(def.meta.language || 'pt-BR').replace(/[^a-zA-Z-]/g, '')}">`)
    .replace('<title>Adventure</title>', () => `<title>${def.meta.title.replace(/[<&]/g, '')}</title>`)
    .replace(/(<meta name="claude:search" content=")[^"]*/, (m, a) => def.meta.search ? a + def.meta.search.replace(/["<&]/g, '') : m)
    .replace('/*AW_CSS*/', () => read('engine/style.css'))
    .replace('/*AW_DATA*/', () => payload)
    .replace('/*AW_ENGINE*/', () => read('engine/aw.js'))
    .replace('/*AW_UI*/', () => read('engine/ui.js'));

  const outDir = opts.out || path.join(ROOT, 'dist');
  fs.mkdirSync(outDir, { recursive: true });
  const outFile = path.join(outDir, `${def.meta.id}-${def.meta.version}.html`);
  fs.writeFileSync(outFile, html);
  return { ok: true, file: outFile, warnings, report };
}

module.exports = { build };

if (require.main === module) {
  const args = process.argv.slice(2);
  const dir = args.find(a => !a.startsWith('--'));
  if (!dir) { console.error('uso: node tools/build.js adventures/<pasta> [--out dist] [--draft]'); process.exit(2); }
  const oi = args.indexOf('--out');
  const r = build(path.resolve(dir), { out: oi >= 0 ? path.resolve(args[oi + 1]) : null, draft: args.includes('--draft') });
  for (const w of r.warnings) console.log('aviso: ' + w);
  if (!r.ok) {
    for (const p of r.problems) console.error('ERRO: ' + p);
    console.error('BUILD BLOQUEADO');
    process.exit(1);
  }
  const rep = r.report;
  console.log(`estados explorados: ${rep.states}; finais alcançados: ${rep.endings.join(', ')}; softlocks: 0`);
  if (rep.clicks) console.log(`só clicando: ${rep.clicks.states} estados; finais: ${rep.clicks.endings.join(', ')}; preso: 0`);
  console.log('ok: ' + path.relative(process.cwd(), r.file));
}
