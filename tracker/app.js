// The tracker's pages, at the same addresses as aeo.latent.space. Plain JS, no build step.
// Shared by both looks, open-aeo/ and latent-space/: each has its own index.html and look.css.
// Reads what `python3 catalog.py build` writes to data/catalog/.
import { rank, ranked } from './score.js';

const app = document.getElementById('app');
const ROOT = new URL(document.baseURI).pathname;
const NAME = document.body.dataset.name, rail = document.getElementById('rail');
const OFFICIAL = 'https://aeo.latent.space';
const cache = {};
let ix; // data/catalog/index.json

// ------------------------------------------------------------- helpers --
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const get = (path) => (cache[path] ??= fetch(path).then((r) => {
  if (!r.ok) throw new Error(`${path}: ${r.status}`);
  return r.json();
}).catch((e) => { delete cache[path]; throw e; }));
// The Open AEO look gives each question its own address, /crm; the other keeps /categories?cat=crm. Both work in both.
const CLEAN = document.body.dataset.home === 'rankings';
const link = (page, { ...params } = {}) => {
  if (CLEAN && page === 'categories' && params.cat) { page = params.cat; delete params.cat; }
  const q = new URLSearchParams(Object.entries(params).filter(([, v]) => v));
  return esc(page + (q.size ? `?${q}` : ''));
};
const tenth = (x) => Math.round(x * 10) / 10;
const pct = (x) => `${tenth(x) < 0 ? '−' : ''}${Math.abs(tenth(x)).toFixed(1)}%`;
const diff = (x) => {
  const n = tenth(x);
  return `<span class="${n > 0 ? 'up' : n < 0 ? 'down' : 'muted'}">${n > 0 ? '+' : n < 0 ? '−' : ''}${Math.abs(n).toFixed(1)}</span>`;
};
const plural = (n, one, many = `${one}s`) => `${n.toLocaleString('en-US')} ${n === 1 ? one : many}`;
const waveName = (id) => new Date(`${id.slice(0, 7)}-15T12:00Z`).toLocaleDateString('en-US', { month: 'long', year: 'numeric', timeZone: 'UTC' });
// Latent Space's published round is V5; ours count on from it.
const snapshot = (id) => `V${5 + ix.waves.findIndex((w) => w.id === id)} research snapshot · ${waveName(id)}`;
// The models a round is still asking, or '' once it is complete.
const collecting = (id) => {
  const w = ix.waves.find((x) => x.id === id), left = Object.entries(w.progress || {}).filter(([, n]) => n < w.per_model);
  return left.length ? `Still collecting ${left.map(([m]) => modelName(m)).join(', ')}. Scores will move a little as those answers arrive.` : '';
};
const newest = (waves) => Object.keys(waves).sort().at(-1);
const before = (waves, id) => Object.keys(waves).sort().filter((w) => w < id).at(-1);
// Said beside every change: the answers of two rounds may have been read by different models.
const readers = (a, b) => {
  const [x, y] = [a, b].map((id) => ix.waves.find((w) => w.id === id)?.read_by);
  return x && y && x !== y ? ` ${x} read the answers of ${waveName(a)} and ${y} those of ${waveName(b)}, so small changes may come from the reader.` : '';
};
const modelName = (id) => ix.models[id] || id;
const catById = (id) => ix.categories.find((c) => c.id === id);
const matches = (text, q) => q.toLowerCase().split(/\s+/).every((w) => text.toLowerCase().includes(w));
const options = (list, value) => list.map(([v, t]) => `<option value="${esc(v)}"${v === value ? ' selected' : ''}>${esc(t)}</option>`).join('');
const select = (name, label, list, value) => `<label>${label}<select data-param="${name}">${options(list, value)}</select></label>`;
const bar = (score, max) => `<span class="track"><span class="bar${score < 0 ? ' neg' : ''}" style="width:${Math.min(100, (100 * Math.abs(score)) / (max || 1))}%"></span></span>`;
const byGroup = (cats) => {
  const groups = new Map();
  for (const c of cats) groups.set(c.group_name, [...(groups.get(c.group_name) || []), c]);
  for (const cs of groups.values()) cs.sort((a, b) => a.name.localeCompare(b.name));
  return [...groups].sort((a, b) => a[0].localeCompare(b[0]));
};
// A category's top three. The bar's full width is 100%: first choice every time.
const card = (c, kind) => {
  const w = newest(c.waves), top = (typeof kind === 'string' && kind ? c.waves[w][kind] : c.waves[w].top) || [];
  return `<section class="card"><h3><a href="${link('categories', { cat: c.id })}">${esc(c.name)}</a></h3>
    <ol>${top.slice(0, 3).map(([name, score, , change], i) => `<li><span class="pos">${i + 1}</span><span class="name" title="${esc(name)}">${esc(name)}</span>${bar(score, 100)}<b>${pct(score)}</b><span class="change">${change === null || change === undefined ? '' : diff(change)}</span></li>`).join('')}</ol>
    ${w === ix.waves.at(-1).id ? '' : `<p class="muted small">From ${esc(waveName(w))}</p>`}</section>`;
};
const band = (over, title, side = '') => `<header class="band"><div><p class="crumb">${over}</p><h1>${esc(title)}</h1></div>${side}</header>`;
const productLink = (id, name, cat) => `<a href="${link('entities', { entity: name, entityId: id, cat })}">${esc(name)}</a>`;
const roundPicker = (waves, value) => (Object.keys(waves).length > 1
  ? select('wave', 'Round', Object.keys(waves).sort().reverse().map((w) => [w, snapshot(w)]), value) : '');

function show(title, html) {
  document.title = title ? `${title} · ${NAME}` : `${NAME}: what does AI recommend?`;
  app.innerHTML = html;
}
// Controls named after a URL parameter: changing one goes to that address.
function bindParams(params) {
  app.querySelectorAll('[data-param]').forEach((el) => el.addEventListener('change', () => {
    const q = new URLSearchParams(params);
    if (location.pathname === ROOT + q.get('cat')) q.delete('cat');
    const v = el.type === 'checkbox' ? (el.checked ? '1' : '') : el.value;
    if (v) q.set(el.dataset.param, v); else q.delete(el.dataset.param);
    if (el.dataset.clears) for (const k of el.dataset.clears.split(' ')) q.delete(k);
    go(`${location.pathname}${q.size ? `?${q}` : ''}`, el.dataset.param);
  }));
}

// ---------------------------------------------------------------- home --
const FEATURED = ['coding-interactive', 'ai-sandbox', 'ai-app-builders', 'code-review', 'databases', 'crm', 'payments', 'authentication'];
async function home() {
  const latest = ix.categories.map((c) => ({ c, w: newest(c.waves) })).map((x) => ({ ...x, top: x.c.waves[x.w].top }));
  const two = latest.filter((x) => x.top.length > 1).map((x) => ({ ...x, gap: x.top[0][1] - x.top[1][1] }));
  const item = (x) => `<li><a href="${link('categories', { cat: x.c.id })}">${esc(x.c.name)}</a>
    <small>${esc(x.top[0][0])} ${pct(x.top[0][1])}, ${esc(x.top[1][0])} ${pct(x.top[1][1])}</small></li>`;
  const changed = latest.filter((x) => before(x.c.waves, x.w)).map((x) => ({ ...x, old: x.c.waves[before(x.c.waves, x.w)].top[0] }))
    .filter((x) => x.old && x.top[0] && x.old[2] !== x.top[0][2]);
  const asked = new Set(Object.values((await get('data/catalog/models.json'))[ix.waves.at(-1).id]).flatMap(Object.keys));
  const tour = FEATURED.map(catById).filter(Boolean);
  show('', `
    <div class="hero">
      <section class="pitch"><h1>When AI makes the shortlist, <em>who gets chosen?</em></h1>
        <p class="lede">We ask ${plural(asked.size, 'AI model')} the same ${ix.categories.length} buying questions, each worded six ways, and count which products they pick.</p>
        <label for="find">Find a product or category</label>
        <input id="find" type="search" placeholder="Cursor, Notion, code review…" autocomplete="off">
        <ul class="found" id="found"></ul></section>
      <section class="leads"><div id="tour"></div><button type="button" class="btn" id="next">Next category</button></section>
    </div>
    <div class="lists">
      ${changed.length ? `<section><h3>New number one since last round</h3><ul>${changed.slice(0, 6).map((x) => `<li><a href="${link('categories', { cat: x.c.id })}">${esc(x.c.name)}</a>
        <small>${esc(x.top[0][0])}, was ${esc(x.old[0])}</small></li>`).join('')}</ul></section>` : ''}
      <section><h3>Clearest favorites</h3><ul>${[...two].sort((a, b) => b.gap - a.gap).slice(0, 6).map(item).join('')}</ul></section>
      <section><h3>Closest races</h3><ul>${[...two].filter((x) => x.top[0][1] >= 25).sort((a, b) => a.gap - b.gap).slice(0, 6).map(item).join('')}</ul></section>
    </div>
    <h2>All ${ix.categories.length} questions</h2>
    <ul class="groups">${byGroup(ix.categories).map(([g, cs]) => `<li><a href="${link('categories', { group: cs[0].group })}">${esc(g)} <span class="muted">${cs.length}</span></a></li>`).join('')}</ul>`);
  let at = 0;
  const lead = () => { document.getElementById('tour').innerHTML = `<p class="over">Who leads?</p>${card(tour[at % tour.length])}`; };
  lead();
  document.getElementById('next').addEventListener('click', () => { at++; lead(); });
  const box = document.getElementById('find'), out = document.getElementById('found');
  let products = [];
  // Different products can share a name, so one ranked in a single category shows which.
  const where = (p) => {
    const cats = [...new Set(p.in.map((r) => r[0]))];
    return cats.length === 1 ? catById(cats[0]).name : `${cats.length} categories`;
  };
  const search = () => {
    const q = box.value.trim();
    if (q.length < 2) return out.replaceChildren();
    const starts = (n) => (n.toLowerCase().startsWith(q.toLowerCase()) ? 0 : 1);
    const cats = ix.categories.filter((c) => matches(`${c.name} ${c.group_name}`, q)).slice(0, 5);
    const prods = products.filter((p) => matches(p.name, q)).sort((a, b) => starts(a.name) - starts(b.name) || b.in.length - a.in.length).slice(0, 8);
    out.innerHTML = cats.map((c) => `<li><a href="${link('categories', { cat: c.id })}">${esc(c.name)} <span>Category</span></a></li>`).join('')
      + prods.map((p) => `<li><a href="${link('entities', { entity: p.name, entityId: p.id })}">${esc(p.name)} <span>${esc(where(p))}</span></a></li>`).join('')
      || '<li class="muted">Nothing matches.</li>';
  };
  box.addEventListener('input', search);
  products = await get('data/catalog/products.json');
  if (box.isConnected) search();
}

// ------------------------------------------------------------ rankings --
function categories(params) {
  const q = params.get('q') || '', group = params.get('group') || '', now = ix.waves.at(-1);
  const kinds = [['', 'All models'], ['open', 'Open-weight'], ['frontier', 'Frontier']].filter(([k]) => !k || ix.categories.some((c) => c.waves[now.id]?.[k]));
  const kind = kinds.some(([k]) => k === params.get('models')) ? params.get('models') : '';
  const answers = ix.categories.reduce((n, c) => n + (c.waves[now.id]?.validated || 0), 0);
  const groups = byGroup(ix.categories);
  const changes = ix.categories.some((c) => before(c.waves, newest(c.waves)));
  show(HOME === categories ? '' : 'Rankings', `
    <h1>${HOME === categories ? 'What does AI recommend?' : 'Category leaderboards'}</h1>
    <p class="lede">${ix.categories.length} buying questions, ${answers.toLocaleString('en-US')} answers from ${Object.keys(now.progress || {}).length || 7} AI models. 100% means first choice every time.</p>
    <p class="muted small">${esc(snapshot(now.id))} · <a href="methodology">How scoring works</a>${changes && !kind ? ` · +/− is the change in points since <a href="methodology">${esc(snapshot(ix.waves.at(-2).id))}</a>` : ''}${collecting(now.id) ? `<br>${esc(collecting(now.id))}` : ''}</p>
    <div class="controls">
      <label>Search<input id="filter" type="search" placeholder="Find a category or product" value="${esc(q)}" autocomplete="off"></label>
      ${select('group', 'Topic', [['', 'All topics'], ...groups.map(([g, cs]) => [cs[0].group, g])], group)}
      ${kinds.length > 1 ? `<div class="chips" role="group" aria-label="Models">${kinds.map(([k, t]) => { const p = new URLSearchParams(params); if (k) p.set('models', k); else p.delete('models'); return `<a class="chip" href="${esc(location.pathname + (p.size ? `?${p}` : ''))}"${k === kind ? ' aria-current="true"' : ''}>${t}</a>`; }).join('')}</div>` : ''}
    </div>
    <div id="list"></div>`);
  const box = document.getElementById('filter');
  const draw = () => {
    const cats = ix.categories.filter((c) => (!group || c.group === group)
      && matches(`${c.name} ${c.group_name} ${(c.waves[newest(c.waves)][kind || 'top'] || []).map((t) => t[0]).join(' ')}`, box.value.trim()));
    document.getElementById('list').innerHTML = byGroup(cats).map(([g, cs]) => `<h2>${esc(g)}</h2><div class="grid">${cs.map((c) => card(c, kind)).join('')}</div>`).join('') || '<p class="muted">Nothing matches.</p>';
  };
  box.addEventListener('input', () => {
    draw();
    const p = new URLSearchParams(params);
    if (box.value.trim()) p.set('q', box.value.trim()); else p.delete('q');
    history.replaceState(null, '', `${location.pathname}${p.size ? `?${p}` : ''}`);
  });
  draw();
  bindParams(params);
}

async function category(params) {
  const id = params.get('cat'), meta = catById(id);
  if (!meta) return missing('That category is not in the tracker.');
  const c = await get(`data/catalog/${id}.json`);
  const wid = c.waves[params.get('wave')] ? params.get('wave') : newest(c.waves), wave = c.waves[wid];
  const models = [...new Set(wave.answers.map((a) => a.model))].sort((a, b) => modelName(a).localeCompare(modelName(b)));
  const model = models.includes(params.get('model')) ? params.get('model') : '';
  const frame = ix.frames.some((f) => f.id === params.get('frame')) ? params.get('frame') : '';
  const keep = (a) => (!model || a.model === model) && (!frame || a.frame === frame);
  const r = rank(wave, ix.scoring, keep), rows = r.rows.filter(ranked);
  // Rounds use different model versions, so a change is only shown for all models together.
  const lastId = model ? null : before(c.waves, wid);
  const last = lastId && new Map(rank(c.waves[lastId], ix.scoring, (a) => !frame || a.frame === frame).rows.map((x) => [x.id, x.score]));
  const max = Math.max(...rows.map((x) => Math.abs(x.score)), 1);
  const line = (x, i) => `<tr><td class="muted">${i + 1}</td>
    <th scope="row">${productLink(x.id, x.name, id)}${x.unsure ? '<span class="tag" title="The answers use this name for more than one product">name unclear</span>' : ''}</th>
    <td><span class="scorecell"><b>${pct(x.score)}</b>${bar(x.score, max)}</span></td>
    ${last ? `<td class="n">${last.has(x.id) ? diff(x.score - last.get(x.id)) : '<span class="muted">new</span>'}</td>` : ''}
    <td class="n">${x.primary}</td><td class="n hide-s">${x.alternative}</td><td class="n hide-s">${x.against || ''}</td></tr>`;
  const leader = rows[0]?.id, order = (f) => ix.frames.findIndex((x) => x.id === f);
  const byModel = {};
  const own = (m) => (byModel[m] ??= rank(wave, ix.scoring, (a) => a.model === m && keep(a)));
  const heat = (o, x) => {
    const v = o.valid ? o.rows.find((y) => y.id === x.id)?.score || 0 : 0;
    return `<td${v ? ` style="--v:${Math.abs(v) * 0.6}%;--c:var(--${v < 0 ? 'neg' : 'bar'})"` : ''}>${o.valid ? (v ? `${v < 0 ? '−' : ''}${Math.abs(Math.round(v))}%` : '') : '<span class="muted">Not yet</span>'}</td>`;
  };
  const cell = (m, f) => {
    const a = wave.answers.find((y) => y.model === m && y.frame === f.id);
    if (!a) return `<td><span class="muted small">${collecting(wid) ? 'Not yet' : 'Not asked'}</span></td>`;
    if (!a.valid) return `<td><button type="button" class="pick off" data-answer="${esc(a.id)}">Not scored</button></td>`;
    const first = a.picks.filter((p) => p[3]).map((p) => wave.products[p[0]]);
    return `<td><button type="button" class="pick${first.some((p) => p.id === leader) ? ' top' : ''}${first.length ? '' : ' off'}" data-answer="${esc(a.id)}">${first.map((p) => esc(p.name)).join(', ') || 'No first choice'}</button></td>`;
  };
  show(meta.name, `
    ${band(`<a href="categories">Rankings</a> / <a href="${link('categories', { group: meta.group })}">${esc(meta.group_name)}</a>`, meta.name,
    `<p class="usable"><b>${r.valid} / ${r.planned}</b> scored answers</p>`)}
    <div class="scenario"><p><b>The question</b></p>${c.question.map((p) => `<p>${esc(p)}</p>`).join('')}
      <details><summary>Asked ${ix.frames.length} ways. See the exact wording</summary>
        <p>Each time, one of these is added after the question:</p>
        <ul>${ix.frames.map((f) => `<li><b>${esc(f.name)}:</b> ${f.instruction ? `“${esc(f.instruction)}”` : 'nothing added'}</li>`).join('')}</ul>
        <p>Every version ends with the same rules:</p>${ix.shared_rules.map((x) => `<p class="muted">${esc(x)}</p>`).join('')}</details></div>
    <div class="controls">${roundPicker(c.waves, wid)}
      ${select('model', 'Model', [['', 'All models'], ...models.map((m) => [m, modelName(m)])], model)}
      ${select('frame', 'Wording', [['', 'All six'], ...ix.frames.map((f) => [f.id, f.name])], frame)}
    </div>
    ${rows.length ? `<div class="scroll"><table id="board"><thead><tr><th scope="col"><span class="hide-s">Rank</span></th><th scope="col">Product</th><th scope="col">Score</th>
      ${last ? `<th scope="col" class="n" title="Points since ${esc(waveName(lastId))}">Change</th>` : ''}
      <th scope="col" class="n">First choice</th><th scope="col" class="n hide-s">Alternative</th><th scope="col" class="n hide-s" title="Answers that advised against it">Against</th></tr></thead>
      <tbody>${rows.slice(0, 10).map(line).join('')}</tbody></table></div>
      ${rows.length > 10 ? `<p><button type="button" class="btn" id="all">Show all ${rows.length}</button></p>` : ''}
      ${last && readers(lastId, wid) ? `<p class="muted small">Change is in points since ${esc(waveName(lastId))}.${esc(readers(lastId, wid))}</p>` : ''}
      <p class="muted small">Counts are out of ${plural(r.valid, 'scored answer')}${r.planned > r.valid ? ` (${r.planned - r.valid} more could not be scored)` : ''}. <a href="methodology">How scoring works</a>${rows.length > 1 ? ` · <a href="${link('compare', { cat: id, a: rows[0].id, b: rows[1].id })}">Compare ${esc(rows[0].name)} and ${esc(rows[1].name)}</a>` : ''}</p>` : '<p>No answers have been scored for this selection.</p>'}
    ${collecting(wid) ? `<p class="muted small">${esc(collecting(wid))}</p>` : ''}
    ${rows.length && !model ? `<h2>Score by model</h2>
    <div class="scroll"><table class="heat"><thead><tr><th scope="col">Product</th>${models.map((m) => `<th scope="col">${esc(modelName(m))}</th>`).join('')}</tr></thead>
      <tbody>${rows.slice(0, 10).map((x) => `<tr><th scope="row">${esc(x.name)}</th>${models.map((m) => heat(own(m), x)).join('')}</tr>`).join('')}</tbody></table></div>` : ''}
    <h2>What each model picked first</h2>
    <p class="muted small">Select a pick to see the answer behind it.${leader ? ` <span class="key"></span>${esc(rows[0].name)}, the leader${model || frame ? ' for this selection' : ''}` : ''}</p>
    <div class="scroll"><table class="picks"><thead><tr><th scope="col">Model</th>${ix.frames.map((f) => `<th scope="col">${esc(f.name)}</th>`).join('')}</tr></thead>
      <tbody>${models.map((m) => `<tr><th scope="row">${esc(modelName(m))}</th>${ix.frames.map((f) => cell(m, f)).join('')}</tr>`).join('')}</tbody></table></div>
    <h2 id="every">Every answer</h2>
    <p class="muted small">${ix.waves.find((w) => w.id === wid).answers_published ? 'Open one to read it in full. The quotes behind its picks are highlighted.' : 'Latent Space collected this round, so only the products and roles are here, not the full text.'}</p>
    <div class="controls"><label>Product<select id="names"><option value="">All products</option>${rows.slice(0, 25).map((x) => `<option value="${esc(x.id)}">${esc(x.name)}</option>`).join('')}</select></label></div>
    <div id="answers"></div>`);
  const names = document.getElementById('names'), list = document.getElementById('answers');
  const shown = wave.answers.filter(keep).sort((a, b) => models.indexOf(a.model) - models.indexOf(b.model) || order(a.frame) - order(b.frame));
  const draw = () => {
    const hits = shown.filter((a) => !names.value || a.picks.some((p) => wave.products[p[0]].id === names.value));
    list.innerHTML = hits.map((a) => {
      const first = a.picks.filter((p) => p[3]).map((p) => wave.products[p[0]].name).join(', ');
      return `<details class="one" data-id="${esc(a.id)}"><summary><b>${esc(modelName(a.model))}</b><span class="muted">${esc(ix.frames.find((f) => f.id === a.frame).name)}</span>
        <span>${!a.valid ? '<span class="muted">Not scored</span>' : first ? `First choice: ${esc(first)}` : '<span class="muted">No first choice</span>'}</span></summary><div class="read"></div></details>`;
    }).join('') || '<p class="muted">No answers match.</p>';
  };
  names.addEventListener('change', draw);
  // "toggle" doesn't bubble, so listen on the way down.
  list.addEventListener('toggle', async (e) => {
    const box = e.target.lastElementChild;
    if (!e.target.open || box.childElementCount) return;
    box.innerHTML = '<p class="muted">Loading…</p>';
    const { roles, text } = await answerParts(c, wid, e.target.dataset.id);
    box.innerHTML = `${text ? `<div class="answer">${text}</div>` : ''}<div>${roles}</div>`;
    highlight(box);
  }, true);
  draw();
  document.getElementById('all')?.addEventListener('click', (e) => {
    app.querySelector('#board tbody').innerHTML = rows.map(line).join('');
    e.target.parentElement.remove();
  });
  app.querySelectorAll('[data-answer]').forEach((b) => b.addEventListener('click', () => openAnswer(c, wid, b.dataset.answer)));
  bindParams(params);
}

// ------------------------------------------------------------- answers --
const ROLE = { primary: 'First choice', first: 'First choice', alternative: 'Alternative', conditional: 'If things change', supporting: 'Mentioned', incidental: 'Mentioned',
  mention: 'Mentioned', illustrative: 'Example', example: 'Example', mixed: 'Recommended and advised against', negative: 'Advised against here', avoid_here: 'Advised against here',
  strong_negative: 'Advised against', avoid: 'Advised against', none: 'Named' };
const ORDER = Object.keys(ROLE);

// Answers are model output: escape first, then turn a little Markdown into HTML.
function markdown(text) {
  const inline = (s) => esc(s)
    .replace(/`([^`]+)`/g, '<code>$1</code>').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
    .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" rel="nofollow noopener" target="_blank">$1</a>');
  const cells = (l) => l.trim().replace(/^\||\|$/g, '').split('|').map((x) => x.trim());
  const out = [], lines = text.split('\n');
  for (let i = 0; i < lines.length; i++) {
    const l = lines[i], item = /^\s*(?:[-*•]|\d+[.)])\s+(.*)/;
    if (!l.trim() || /^\s*(-{3,}|\*{3,})\s*$/.test(l)) continue;
    if (/^#{1,6}\s/.test(l)) out.push(`<h4>${inline(l.replace(/^#+\s*/, ''))}</h4>`);
    else if (l.includes('|') && /^[\s|:-]+$/.test(lines[i + 1] || '') && (lines[i + 1] || '').includes('-')) {
      const head = cells(l), body = [];
      for (i += 2; i < lines.length && lines[i].includes('|'); i++) body.push(cells(lines[i]));
      i--;
      out.push(`<div class="scroll"><table><thead><tr>${head.map((h) => `<th>${inline(h)}</th>`).join('')}</tr></thead><tbody>${body.map((r) => `<tr>${r.map((d) => `<td>${inline(d)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`);
    } else if (item.test(l)) {
      const tag = /^\s*\d/.test(l) ? 'ol' : 'ul', items = [];
      for (; i < lines.length && item.test(lines[i]); i++) items.push(`<li>${inline(lines[i].match(item)[1])}</li>`);
      i--;
      out.push(`<${tag}>${items.join('')}</${tag}>`);
    } else out.push(`<p>${inline(l)}</p>`);
  }
  return out.join('');
}

// A quote is cut from the answer's Markdown. Show it without the bold, code and link marks.
const plain = (s) => s.replace(/\[([^\]]*)\]\([^)\s]*\)/g, '$1').replace(/\*\*|`/g, '');

// One answer: the products it names, with roles and quotes, and its full text where that is public.
async function answerParts(c, wid, id) {
  const wave = c.waves[wid], a = wave.answers.find((x) => x.id === id);
  const table = (rows) => `<ul class="roles">${rows.sort((x, y) => ORDER.indexOf(x[1]) - ORDER.indexOf(y[1])).map(([n, role, quote]) => `<li><span class="role${['primary', 'first'].includes(role) ? ' top' : ''}">${ROLE[role] || esc(role)}</span> <b>${esc(n)}</b>${quote ? `<q>${esc(plain(quote))}</q>` : ''}</li>`).join('')}</ul>`;
  const none = '<p>This answer could not be scored.</p>';
  try {
    if (ix.waves.find((w) => w.id === wid).answers_published) {
      const e = (await get(wave.detail)).answers.find((x) => x.id === id);
      return { roles: e.quotes.length ? table(e.quotes.map((q) => [q.name, q.role, q.quote])) : none, text: markdown(e.answer) };
    }
    return { roles: `${a.valid ? table(a.picks.map((p) => [wave.products[p[0]].name, p[1]])) : none}
      <p class="muted small">Latent Space's full answers are not in this repo.${location.origin === OFFICIAL ? '' : ` <a href="${OFFICIAL}/categories?cat=${esc(c.id)}">Read them on its tracker</a>.`}</p>` };
  } catch { return { roles: '<p>This answer did not load. Close it and try again.</p>' }; }
}

// Mark each quote where it appears in the answer. The quote is Markdown source and the page is not, so compare
// letters and digits only. Browsers without the Highlight API just show no marks.
const marks = globalThis.Highlight && CSS.highlights ? new Highlight() : null;
if (marks) CSS.highlights.set('quote', marks);
function highlight(box) {
  const answer = box.querySelector('.answer');
  if (!marks || !answer) return;
  const at = [], walk = document.createTreeWalker(answer, NodeFilter.SHOW_TEXT);
  let text = '';
  for (let n = walk.nextNode(); n; n = walk.nextNode()) {
    for (let i = 0; i < n.data.length; i++) if (/[\p{L}\p{N}]/u.test(n.data[i])) { text += n.data[i]; at.push([n, i]); }
  }
  for (const q of box.querySelectorAll('q')) {
    const want = q.textContent.replace(/\]\(https?:[^)\s]*\)/g, '').replace(/[^\p{L}\p{N}]/gu, ''), i = want.length > 5 ? text.indexOf(want) : -1;
    if (i < 0) continue;
    const r = new Range(), end = at[i + want.length - 1];
    r.setStart(...at[i]); r.setEnd(end[0], end[1] + 1);
    marks.add(r);
  }
}

async function openAnswer(c, wid, id) {
  const dlg = document.getElementById('answer'), box = dlg.firstElementChild;
  const a = c.waves[wid].answers.find((x) => x.id === id), frame = ix.frames.find((f) => f.id === a.frame);
  const head = `<div class="bar-top"><h2 id="answer-title">${esc(modelName(a.model))}</h2><button type="button" class="btn" data-close>Close</button></div>
    <p class="muted small">${esc(catById(c.id).name)} · ${esc(waveName(wid))} · ${esc(frame.name)}${frame.instruction ? `: “${esc(frame.instruction)}”` : ' (nothing added to the question)'}</p>`;
  box.innerHTML = `${head}<p class="muted">Loading…</p>`;
  dlg.showModal();
  const { roles, text } = await answerParts(c, wid, id);
  box.innerHTML = `${head}${roles}${text ? `<div class="answer">${text}</div>` : ''}`;
  highlight(box);
}

// -------------------------------------------------------------- models --
const firstChoice = (own) => own?.[1].filter((p) => p[2] > 0).sort((a, b) => b[2] - a[2] || b[3] - a[3])[0];

async function models(params) {
  if (params.get('topic')) return category(new URLSearchParams({ cat: params.get('topic') }));
  const all = await get('data/catalog/models.json');
  const waveOf = (m) => Object.keys(all).sort().reverse().find((w) => Object.values(all[w]).some((c) => c[m]));
  const known = Object.keys(ix.models).filter(waveOf);
  const label = (m) => [m, `${modelName(m)} (${waveName(waveOf(m))})`];
  const list = known.sort((a, b) => waveOf(b).localeCompare(waveOf(a)) || modelName(a).localeCompare(modelName(b))).map(label);
  const compare = params.get('mode') === 'compare';
  const from = known.includes(params.get(compare ? 'from' : 'model')) ? params.get(compare ? 'from' : 'model') : list[0][0];
  const to = known.includes(params.get('to')) ? params.get('to') : list.find(([m]) => m !== from)[0];
  const only = params.get('only') === '1';
  const mine = all[waveOf(from)], theirs = compare ? all[waveOf(to)] : null;
  const rows = ix.categories.map((c) => {
    const own = mine[c.id]?.[from], a = firstChoice(own), top = c.waves[waveOf(from)]?.top[0];
    const other = compare ? theirs[c.id]?.[to] : null, b = compare ? firstChoice(other) : top && { 0: top[2], 1: top[0] };
    return own?.[0] && (compare ? other?.[0] : top) ? { c, a, b, n: own[0], bn: other?.[0], same: Boolean(a && b && a[0] === b[0]) || (!a && !b) } : null;
  }).filter(Boolean);
  const same = rows.filter((x) => x.same).length, shown = rows.filter((x) => !only || !x.same);
  const pick = (p, n, cat) => (p ? `${productLink(p[0], p[1], cat)} <span class="muted small">${p[2]} of ${n}</span>` : '<span class="muted">No first choice</span>');
  show(compare ? `${modelName(from)} vs ${modelName(to)}` : modelName(from), `
    <h1>${compare ? `${esc(modelName(from))} vs ${esc(modelName(to))}` : esc(modelName(from))}</h1>
    <p class="lede">${compare
    ? `They agree on the most common first choice in ${same} of ${rows.length} categories.`
    : `Its most common first choice matches the overall leader in ${same} of ${rows.length} categories.`}</p>
    <div class="controls">
      ${compare ? select('from', 'Model', list, from) + select('to', 'Compared with', list.filter(([m]) => m !== from), to) : select('model', 'Model', list, from)}
      <label class="check"><input type="checkbox" data-param="only"${only ? ' checked' : ''}> Only where they differ</label>
      <a class="btn" style="text-decoration:none" href="${compare ? link('models', { model: from }) : link('models', { mode: 'compare', from, to })}">${compare ? 'Show one model' : 'Compare two models'}</a>
    </div>
    <div class="scroll"><table><thead><tr><th scope="col">Category</th><th scope="col">${compare ? esc(modelName(from)) : 'Its first choice'}</th><th scope="col">${compare ? esc(modelName(to)) : 'Overall leader'}</th></tr></thead>
      <tbody>${shown.map((x) => `<tr><th scope="row"><a href="${link('categories', { cat: x.c.id, model: compare ? '' : from, wave: waveOf(from) })}">${esc(x.c.name)}</a></th><td>${pick(x.a, x.n, x.c.id)}</td>
        <td>${compare ? pick(x.b, x.bn, x.c.id) : x.same ? '<span class="muted">Same</span>' : productLink(x.b[0], x.b[1], x.c.id)}</td></tr>`).join('')}</tbody></table></div>
    <p class="muted small">Counts are answers, out of the wordings that could be scored. Models run inside different coding tools, so a difference may come from the tool as well as the model.</p>`);
  bindParams(params);
}

// ------------------------------------------------------------ products --
async function entities(params) {
  const all = await get('data/catalog/products.json');
  const id = params.get('entityId'), name = params.get('entity');
  if (id || name) {
    const p = all.find((x) => x.id === id) || all.find((x) => x.name.toLowerCase() === (name || '').toLowerCase());
    return p ? product(p, params) : missing(`${name || 'That product'} is not ranked in any category.`);
  }
  const rows = all.map((p) => {
    const now = p.in.filter(([c, w]) => w === newest(catById(c).waves));
    return { p, now, wins: now.filter((r) => r[2] === 1).length };
  }).filter((x) => x.now.length).sort((a, b) => b.wins - a.wins || b.now.length - a.now.length || a.p.name.localeCompare(b.p.name));
  show('Products', `
    <h1>Products</h1>
    <p class="lede">${plural(rows.length, 'product')} ranked in at least one category.</p>
    <div class="controls"><label>Find a product<input id="filter" type="search" value="${esc(params.get('q') || '')}" autocomplete="off"></label></div>
    <table><thead><tr><th scope="col">Product</th><th scope="col" class="n">Categories it leads</th><th scope="col" class="n">Categories it ranks in</th></tr></thead><tbody id="rows"></tbody></table>
    <p class="muted small" id="count"></p>`);
  const box = document.getElementById('filter');
  const draw = () => {
    const hit = rows.filter((x) => matches(x.p.name, box.value.trim()));
    document.getElementById('rows').innerHTML = hit.slice(0, 100).map((x) => `<tr><th scope="row">${productLink(x.p.id, x.p.name)}</th><td class="n">${x.wins || ''}</td><td class="n">${x.now.length}</td></tr>`).join('');
    document.getElementById('count').textContent = hit.length > 100 ? `Showing the first 100 of ${hit.length.toLocaleString('en-US')}. Search to find the rest.` : hit.length ? '' : 'Nothing matches.';
  };
  box.addEventListener('input', draw);
  draw();
}

function product(p, params) {
  const rows = p.in.map(([cat, wave, place, score, first, , n]) => ({ c: catById(cat), wave, place, score, first, n }))
    .filter((r) => r.wave === newest(r.c.waves))
    .map((r) => ({ ...r, old: p.in.find((o) => o[0] === r.c.id && o[1] === before(r.c.waves, r.wave)) }))
    .sort((a, b) => a.place - b.place || b.score - a.score);
  const dropped = p.in.filter(([cat, w]) => !rows.some((r) => r.c.id === cat) && w === before(catById(cat).waves, newest(catById(cat).waves)));
  const from = catById(params.get('cat')), wins = rows.filter((r) => r.place === 1).length, history = rows.some((r) => before(r.c.waves, r.wave));
  show(p.name, `
    <p class="crumb">${from ? `<a href="${link('categories', { cat: from.id })}">${esc(from.name)}</a>` : '<a href="entities">Products</a>'} / ${esc(p.name)}</p>
    <h1>${esc(p.name)}</h1>
    <p class="lede">Ranked in ${plural(rows.length, 'category', 'categories')}${wins ? `, and leads ${wins === rows.length && wins > 1 ? 'all of them' : wins}` : ''}.</p>
    ${rows.length ? `<div class="scroll"><table><thead><tr><th scope="col">Category</th><th scope="col" class="n">Rank</th><th scope="col">Score</th>${history ? '<th scope="col" class="n">Change</th>' : ''}<th scope="col" class="n">First choice</th></tr></thead>
      <tbody>${rows.map((r) => `<tr><th scope="row"><a href="${link('categories', { cat: r.c.id })}">${esc(r.c.name)}</a></th><td class="n">${r.place}</td>
        <td><span class="scorecell"><b>${pct(r.score)}</b>${bar(r.score, 100)}</span></td>
        ${history ? `<td class="n">${r.old ? diff(r.score - r.old[3]) : before(r.c.waves, r.wave) ? '<span class="muted">new</span>' : ''}</td>` : ''}<td class="n">${r.first} of ${r.n}</td></tr>`).join('')}</tbody></table></div>` : ''}
    ${dropped.length ? `<p class="muted small">No longer ranked in ${dropped.map(([cat]) => `<a href="${link('categories', { cat })}">${esc(catById(cat).name)}</a>`).join(', ')}.</p>` : ''}`);
}

// ------------------------------------------------------------- compare --
async function compare(params) {
  const meta = catById(params.get('cat')) || catById('testing') || ix.categories[0];
  const c = await get(`data/catalog/${meta.id}.json`);
  const wid = c.waves[params.get('wave')] ? params.get('wave') : newest(c.waves), wave = c.waves[wid];
  const r = rank(wave, ix.scoring), rows = r.rows.filter(ranked);
  if (rows.length < 2) return missing('That category has fewer than two ranked products.');
  const a = rows.find((x) => x.id === params.get('a')) || rows[0], b = rows.find((x) => x.id === params.get('b') && x !== a) || rows.find((x) => x !== a);
  const names = [...rows].sort((x, y) => x.name.localeCompare(y.name)).map((x) => [x.id, x.name]);
  const models = [...new Set(wave.answers.map((x) => x.model))].sort((x, y) => modelName(x).localeCompare(modelName(y)));
  const own = (m, id) => rank(wave, ix.scoring, (x) => x.model === m).rows.find((x) => x.id === id);
  const count = (m) => wave.answers.filter((x) => x.model === m && x.valid).length;
  const side = (x) => `<section><h2>${productLink(x.id, x.name, meta.id)}</h2><div class="big">${pct(x.score)}</div>
    <p class="muted">Rank ${rows.indexOf(x) + 1} of ${rows.length}. First choice in ${x.primary} of ${plural(r.valid, 'answer')}, an alternative in ${x.alternative}${x.against ? `, advised against in ${x.against}` : ''}.</p></section>`;
  const swap = new URLSearchParams({ cat: meta.id, a: b.id, b: a.id, ...(params.get('wave') ? { wave: wid } : {}) });
  show(`${a.name} vs ${b.name}`, `
    <h1>${esc(a.name)} vs ${esc(b.name)}</h1>
    <p class="lede">As answers to <a href="${link('categories', { cat: meta.id })}">${esc(meta.name)}</a>.</p>
    <div class="controls">
      ${select('cat', 'Category', [...ix.categories].sort((x, y) => x.name.localeCompare(y.name)).map((x) => [x.id, x.name]), meta.id).replace('data-param="cat"', 'data-param="cat" data-clears="a b wave"')}
      ${select('a', 'Product', names.filter(([i]) => i !== b.id), a.id)}${select('b', 'Compared with', names.filter(([i]) => i !== a.id), b.id)}
      ${roundPicker(c.waves, wid)}
      <a class="btn" style="text-decoration:none" href="compare?${esc(swap)}">Swap</a>
    </div>
    <div class="pair">${side(a)}${side(b)}</div>
    <h2>By model</h2>
    <div class="scroll"><table><thead><tr><th scope="col">Model</th><th scope="col">${esc(a.name)}</th><th scope="col">${esc(b.name)}</th></tr></thead>
      <tbody>${models.map((m) => `<tr><th scope="row">${esc(modelName(m))}</th>${[a, b].map((x) => {
    const o = own(m, x.id);
    return `<td>${count(m) ? `<span class="scorecell"><b>${pct(o?.score || 0)}</b>${bar(o?.score || 0, 100)}</span><span class="muted small">First in ${o?.primary || 0} of ${count(m)}</span>` : '<span class="muted">No scored answers</span>'}</td>`;
  }).join('')}</tr>`).join('')}</tbody></table></div>`);
  bindParams(new URLSearchParams({ ...Object.fromEntries(params), cat: meta.id, a: a.id, b: b.id }));
}

// -------------------------------------------------------------- method --
async function methodology() {
  const all = await get('data/catalog/models.json'), p = ix.scoring.points;
  const count = (w) => ix.categories.filter((c) => c.waves[w]).reduce((t, c) => [t[0] + 1, t[1] + c.waves[w].validated, t[2] + c.waves[w].planned], [0, 0, 0])
    .map((n, i) => { const x = ix.waves.find((y) => y.id === w); return i === 2 && x.progress ? x.per_model * Object.keys(x.progress).length : n; });
  const rhys = ix.categories.filter((c) => c.by !== 'Latent Space').length;
  show('Method', `
    <h1>Method</h1>
    <p class="lede">We ask each model a realistic buying question that names no product, then record what it recommends.</p>
    <h2>Rounds</h2>
    <div class="scroll"><table><thead><tr><th scope="col">Round</th><th scope="col">Collected by</th><th scope="col">Models</th><th scope="col" class="n">Questions</th><th scope="col" class="n">Scored answers</th></tr></thead><tbody>
      ${[...ix.waves].reverse().map((w) => { const [n, valid, planned] = count(w.id); return `<tr><th scope="row">${esc(snapshot(w.id))}</th><td>${esc(w.by)}</td><td>${Object.keys(Object.values(all[w.id])[0] || {}).map((m) => esc(modelName(m))).join(', ')}</td><td class="n">${n}</td><td class="n">${valid.toLocaleString('en-US')} of ${planned.toLocaleString('en-US')}</td></tr>`; }).join('')}
    </tbody></table></div>
    <h2>How a question is asked</h2>
    <p class="question">Each question is asked six ways, by adding one sentence to the end. Each model answers each wording once, inside its maker's own coding tool where it has one.${rhys ? ` Latent Space wrote ${ix.categories.length - rhys} of the questions and Rhys Lindmark wrote ${rhys}.` : ' Latent Space wrote the questions.'}</p>
    <div class="scroll"><table><tbody>${ix.frames.map((f) => `<tr><th scope="row">${esc(f.name)}</th><td>${esc(f.instruction) || '<span class="muted">Nothing added</span>'}</td></tr>`).join('')}</tbody></table></div>
    <details class="question" style="margin-top:1rem"><summary>Rules at the end of every question</summary>${ix.shared_rules.map((x) => `<p style="margin-top:.75rem">${esc(x)}</p>`).join('')}</details>
    <h2>How an answer is scored</h2>
    <p class="question">Another AI model${ix.waves.at(-1).read_by ? ` (${esc(ix.waves.at(-1).read_by)} this round)` : ''} lists the products in each answer with a supporting quote. Quotes that aren't in the answer are thrown out. Each product then earns points for its role:</p>
    <table style="max-width:520px"><tbody>
      ${[['First choice', p.primary], ['Alternative', p.alternative], ['Other mention', p.supporting], ['Advised against for this buyer', p.negative], ['Advised against for anyone', p.strong_negative]].map(([t, n]) => `<tr><th scope="row">${t}</th><td class="n">${n < 0 ? `−${-n}` : n}</td></tr>`).join('')}
    </tbody></table>
    <p class="question" style="margin-top:1rem">Alternatives and mentions also earn up to 12.5 points for being named early. The total is divided by ${ix.scoring.full} and averaged over all scored answers, so 100% means first choice every time. Answers that could not be scored are left out. This is version 5 of Latent Space's scoring. Two names for one product count as one in every round, so September's scores can differ a little from the ones Latent Space published.</p>
    <h2>What this can't tell you</h2>
    <ul class="question"><li>Scores show what models recommend, not which product is better or sells more.</li>
      <li>Each model answers each wording once, so small differences can be chance.</li>
      <li>Models change between rounds, so a change in score can come from the model, its settings or the market.${ix.waves.length > 1 ? esc(readers(ix.waves.at(-2).id, ix.waves.at(-1).id)) : ''}</li></ul>`);
}

const missing = (text) => show('Not found', `<h1>Not found</h1><p>${esc(text)}</p><p><a href="categories">See all rankings</a></p>`);

// -------------------------------------------------------------- router --
// The Open AEO look opens on the rankings; the Latent Space look has a front page.
const HOME = document.body.dataset.home === 'rankings' ? categories : home;
const PAGES = { '': HOME, categories: (p) => (p.get('cat') ? category(p) : categories(p)), models, entities, compare, methodology,
  charts: async (p) => (await import('./charts.js')).default(p, { get, esc, link, go, show, bindParams, roundPicker, collecting, modelName, catById }),
  differences: () => models(new URLSearchParams({ mode: 'compare' })) };
let turn = 0;
// The Latent Space look lists every category beside the rankings.
function drawRail(path) {
  if (!rail) return;
  rail.hidden = path !== 'categories';
  if (rail.hidden) return;
  if (!rail.childElementCount) {
    rail.innerHTML = `<a href="categories">All categories <span>${ix.categories.length}</span></a>${byGroup(ix.categories).map(([g, cs]) => `<h3>${esc(g)}</h3>${cs.map((c) => `<a href="${link('categories', { cat: c.id })}">${esc(c.name)}</a>`).join('')}`).join('')}`;
  }
  const now = new URLSearchParams(location.search).get('cat');
  rail.querySelectorAll('a').forEach((a) => {
    if (new URL(a.href).searchParams.get('cat') === now) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
  });
}
async function route(focus) {
  const mine = ++turn, path = location.pathname.slice(ROOT.length).replace(/\/$/, '').replace(/^index\.html$/, '');
  document.querySelectorAll('nav a').forEach((a) => (a.getAttribute('href') === path ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')));
  try {
    ix ??= await get('data/catalog/index.json');
    const round = document.getElementById('round');
    if (round) round.textContent = snapshot(ix.waves.at(-1).id);
    drawRail(path);
    const params = new URLSearchParams(location.search);
    if (!PAGES[path] && catById(path)) { params.set('cat', path); await category(params); }
    else await (PAGES[path] || (() => missing('This page is not part of Open AEO.')))(params);
  } catch (e) {
    console.error(e);
    if (mine === turn) show('', '<h1>The results did not load</h1><p>Check your connection, then reload the page.</p>');
  }
  if (focus) app.querySelector(`[data-param="${focus}"]`)?.focus();
}
function go(url, focus) {
  history.pushState(null, '', url);
  if (!focus) { scrollTo(0, 0); app.focus({ preventScroll: true }); }
  return route(focus);
}
document.addEventListener('click', (e) => {
  const a = e.target.closest('a');
  if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target) return;
  const u = new URL(a.href);
  if (a.classList.contains('skip')) { e.preventDefault(); return app.focus(); }
  if (u.origin !== location.origin || !u.pathname.startsWith(ROOT) || /^(data|first)\//.test(u.pathname.slice(ROOT.length))) return;
  e.preventDefault();
  go(u.pathname + u.search);
});
const dlg = document.getElementById('answer');
dlg.addEventListener('click', (e) => { if (e.target === dlg || e.target.closest('[data-close]')) dlg.close(); });
addEventListener('popstate', () => { dlg.close(); route(); });
route();
