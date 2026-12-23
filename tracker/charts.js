// The Charts page. The numbers come from data/catalog/charts.json, which charts.py makes.
// Color is always one hue, light to dark. Every chart has its numbers in the page or in a table.
const NS = 'http://www.w3.org/2000/svg';
const svg = (name, attrs) => {
  const el = document.createElementNS(NS, name);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
  return el;
};
const shade = (v) => `color-mix(in srgb, var(--bar) ${Math.round(7 + 93 * v)}%, var(--bg))`;
const whole = (x) => `${Math.round(100 * x)}%`;
const median = (list) => { const s = [...list].sort((a, b) => a - b), n = s.length; return (s[(n - 1) >> 1] + s[n >> 1]) / 2; };
const and = (list) => (list.length < 2 ? list.join('') : `${list.slice(0, -1).join(', ')} and ${list.at(-1)}`);

let tip;
function showTip(x, y, lines) {
  if (!tip?.isConnected) { tip = document.createElement('div'); tip.className = 'tip'; tip.setAttribute('role', 'status'); document.body.append(tip); }
  tip.replaceChildren(...lines.filter(Boolean).map((text, i) => { const p = document.createElement(i ? 'span' : 'b'); p.textContent = text; return p; }));
  tip.hidden = false;
  const w = tip.offsetWidth, h = tip.offsetHeight;
  tip.style.left = `${Math.max(8, Math.min(innerWidth - w - 8, x + 14))}px`;
  tip.style.top = `${y + h + 22 > innerHeight ? y - h - 12 : y + 16}px`;
}
const hideTip = () => { if (tip) tip.hidden = true; };

// Pointer, touch and arrow keys for a drawing. find(x, y) gives the mark there, move(mark, key) the next one,
// mark(mark) outlines it and returns where it is, and open(mark) follows it.
function explore(el, { start, find, move, outline, lines, open }) {
  let now = null, before = null;
  const set = (m, x, y) => {
    now = m;
    if (!m) { outline(null); return hideTip(); }
    const [mx, my] = outline(m), box = el.getBoundingClientRect();
    showTip(x ?? box.left + mx, y ?? box.top + my, lines(m));
  };
  const at = (e) => { const b = el.getBoundingClientRect(); return find(e.clientX - b.left, e.clientY - b.top); };
  el.addEventListener('pointermove', (e) => { if (e.pointerType !== 'touch') set(at(e), e.clientX, e.clientY); });
  el.addEventListener('pointerleave', (e) => { if (e.pointerType !== 'touch') set(null); });
  // A first tap shows the numbers and a second one on the same mark opens it.
  el.addEventListener('pointerdown', (e) => { before = e.pointerType === 'touch' ? now ?? 0 : null; });
  el.addEventListener('click', (e) => {
    const m = at(e);
    if (m && (before === null || before === m)) { hideTip(); return open(m); }
    set(m, e.clientX, e.clientY);
  });
  el.addEventListener('focus', () => { if (el.matches(':focus-visible')) set(now || start); });
  el.addEventListener('blur', () => set(null));
  el.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && now) { hideTip(); return open(now); }
    if (e.key === 'Escape') return set(null);
    if (!e.key.startsWith('Arrow')) return;
    e.preventDefault();
    set(move(now || start, e.key));
  });
}

// Every model (rows) by every question (columns): the share of its answers that name the most common first choice.
function wall(box, data, rows, { name, open }) {
  const cols = data.questions, H = 24, gap = 2, W = Math.max(box.clientWidth, cols.length * 4), w = W / cols.length;
  const el = svg('svg', { width: W, height: rows.length * H, tabindex: 0, role: 'img', 'aria-label': 'Each model by each question. Use the arrow keys to read a cell, or see the table below.' });
  rows.forEach((m, r) => cols.forEach((q, c) => {
    const v = q.models[m];
    if (!v) return;
    const cell = svg('rect', { x: (c * w).toFixed(2), y: r * H, width: Math.max(1, w - (w > 5 ? 1 : 0.5)).toFixed(2), height: H - gap });
    cell.style.fill = shade(v[0] / v[1]);
    el.append(cell);
  }));
  const ring = svg('rect', { class: 'ring', width: w + 2, height: H + 2, visibility: 'hidden' });
  el.append(ring);
  const axis = document.createElement('p');
  axis.className = 'axis';
  axis.style.width = `${W}px`;
  axis.append(...['← Most agreement', 'Least agreement →'].map((t) => { const s = document.createElement('span'); s.textContent = t; return s; }));
  box.replaceChildren(el, axis);
  // One object per cell, so the same cell is always the same mark.
  const cells = rows.map((m, r) => cols.map((q, c) => ({ m, q, r, c })));
  const clamp = (x, n) => Math.max(0, Math.min(n - 1, x));
  explore(el, {
    start: cells[0][0],
    find: (x, y) => cells[clamp(Math.floor(y / H), rows.length)][clamp(Math.floor(x / w), cols.length)],
    move: ({ r, c }, key) => cells[clamp(r + (key === 'ArrowDown') - (key === 'ArrowUp'), rows.length)][clamp(c + (key === 'ArrowRight') - (key === 'ArrowLeft'), cols.length)],
    outline: (t) => {
      ring.setAttribute('visibility', t ? 'visible' : 'hidden');
      if (!t) return null;
      ring.setAttribute('x', t.c * w - 1.5); ring.setAttribute('y', t.r * H - 2);
      const left = t.c * w;
      if (left < box.scrollLeft || left > box.scrollLeft + box.clientWidth - w) box.scrollLeft = left - box.clientWidth / 2;
      return [left + w, t.r * H + H / 2];
    },
    lines: ({ m, q }) => {
      const v = q.models[m];
      return [name(q.id), v ? `${name(m)}: ${v[0]} of ${v[1]} answers name ${q.favorite} first` : `${name(m)}: not asked yet`,
        v && v[2] && v[2] !== q.favorite ? `Its own favorite: ${v[2]}, ${v[3]} of ${v[1]}` : v && !v[2] ? 'It named no first choice' : ''];
    },
    open: ({ m, q }) => open(q.id, q.models[m] ? m : ''),
  });
}

// One row per topic, one dot per question, placed by how many answers name its most common first choice.
function strips(box, topics, { name, open }) {
  const R = 5, pad = 10, W = box.clientWidth - 2 * pad, top = 22;
  const dots = [];
  let y = top;
  const drawn = topics.map((t) => {
    // Dots that would overlap move up and down from the row's middle.
    const row = [];
    for (const q of [...t.questions].sort((a, b) => a.share - b.share)) {
      const x = pad + q.share * W;
      let k = 0;
      const off = (n) => (n % 2 ? -1 : 1) * Math.ceil(n / 2) * (2 * R + 1);
      while (row.some((d) => Math.hypot(d.x - x, d.dy - off(k)) < 2 * R + 0.5)) k++;
      row.push({ q, x, dy: off(k) });
    }
    const up = Math.max(0, ...row.map((d) => -d.dy)), down = Math.max(0, ...row.map((d) => d.dy));
    const h = up + down + 2 * R + 14, mid = y + up + R + 7;
    row.forEach((d) => { d.y = mid + d.dy; });
    dots.push(...row);
    const out = { ...t, mid, y, h, row };
    y += h;
    return out;
  });
  const el = svg('svg', { width: box.clientWidth, height: y + 2, tabindex: 0, role: 'img', 'aria-label': 'Each question by topic and by how many answers agree on its first choice. Use the arrow keys to read a dot, or see the table below.' });
  for (const g of [0, 25, 50, 75, 100]) {
    const x = pad + (g / 100) * W;
    el.append(svg('line', { class: 'gridline', x1: x, x2: x, y1: top - 4, y2: y }));
    const label = svg('text', { x: g === 0 ? 0 : g === 100 ? box.clientWidth : x, y: 11, 'text-anchor': g === 0 ? 'start' : g === 100 ? 'end' : 'middle' });
    label.textContent = `${g}%`;
    el.append(label);
  }
  for (const t of drawn) {
    const x = pad + t.median * W;
    el.append(svg('line', { class: 'median', x1: x, x2: x, y1: t.y + 3, y2: t.y + t.h - 3 }));
  }
  for (const d of dots) el.append(svg('circle', { class: 'dot', cx: d.x, cy: d.y, r: R }));
  const ring = svg('circle', { class: 'ring', r: R + 2, visibility: 'hidden' });
  el.append(ring);
  box.replaceChildren(el);
  const near = (list, x, y2) => list.reduce((a, b) => (Math.hypot(a.x - x, a.y - y2) <= Math.hypot(b.x - x, b.y - y2) ? a : b));
  const order = drawn.map((t) => t.row);
  explore(el, {
    start: order[0][0],
    find: (x, y2) => { const d = near(dots, x, y2); return Math.hypot(d.x - x, d.y - y2) < 20 ? d : null; },
    move: (d, key) => {
      const r = order.findIndex((row) => row.includes(d)), i = order[r].indexOf(d);
      if (key === 'ArrowLeft' || key === 'ArrowRight') return order[r][Math.max(0, Math.min(order[r].length - 1, i + (key === 'ArrowRight' ? 1 : -1)))];
      return near(order[Math.max(0, Math.min(order.length - 1, r + (key === 'ArrowDown' ? 1 : -1)))], d.x, d.y);
    },
    outline: (d) => {
      ring.setAttribute('visibility', d ? 'visible' : 'hidden');
      if (!d) return null;
      ring.setAttribute('cx', d.x); ring.setAttribute('cy', d.y);
      return [d.x, d.y];
    },
    lines: ({ q }) => [name(q.id), `${whole(q.share)} of answers name ${q.favorite} first`, `${q.first} of ${q.answers} answers`],
    open: ({ q }) => open(q.id, ''),
  });
  return drawn;
}

// Put each model next to the one it agrees with most, so alike models form blocks.
function neighbors(models, share) {
  const left = [...models], mean = (m) => models.reduce((t, n) => t + (n === m ? 0 : share(m, n) ?? 0), 0);
  const out = [left.splice(left.indexOf([...left].sort((a, b) => mean(b) - mean(a))[0]), 1)[0]];
  while (left.length) {
    const next = [...left].sort((a, b) => (share(out.at(-1), b) ?? 0) - (share(out.at(-1), a) ?? 0))[0];
    out.push(left.splice(left.indexOf(next), 1)[0]);
  }
  return out;
}

export default async function chartsPage(params, { get, esc, link, go, show, bindParams, roundPicker, collecting, modelName, catById }) {
  const all = await get('data/catalog/charts.json');
  const wid = all[params.get('wave')] ? params.get('wave') : Object.keys(all).sort().at(-1), d = all[wid];
  const name = (id) => catById(id)?.name || modelName(id);
  const open = (cat, model) => go(new URL(link('categories', { cat, model, wave: wid === Object.keys(all).sort().at(-1) ? '' : wid }).replace(/&#38;/g, '&'), document.baseURI).href);
  const data = { ...d, questions: d.questions.map((q) => ({ ...q, share: q.first / q.answers })).sort((a, b) => b.share - a.share || name(a.id).localeCompare(name(b.id))) };
  const qs = data.questions, total = {};
  for (const m of d.models) { const v = qs.map((q) => q.models[m]).filter(Boolean); total[m] = v.reduce((t, x) => t + x[0], 0) / v.reduce((t, x) => t + x[1], 0); }
  const rows = [...d.models].sort((a, b) => total[b] - total[a]);
  const sure = qs.filter((q) => q.first === q.answers), split = qs.at(-1), half = qs.filter((q) => q.share < 0.5).length;

  const groups = Map.groupBy ? Map.groupBy(qs, (q) => catById(q.id).group_name) : qs.reduce((g, q) => { const k = catById(q.id).group_name; return g.set(k, [...(g.get(k) || []), q]); }, new Map());
  const topics = [...groups].map(([topic, questions]) => ({ topic, questions, median: median(questions.map((q) => q.share)) })).sort((a, b) => b.median - a.median);

  // Which maker's models each model names first, against what the other makers' models say.
  const home = Object.keys(d.home), theirs = (who) => { const x = home.filter((m) => d.home[m].maker !== who).map((m) => d.home[m].share[who] || 0); return x.reduce((a, b) => a + b, 0) / x.length; };
  const seen = (who) => home.reduce((t, m) => t + (d.home[m].share[who] || 0), 0);
  const makers = [...new Set(home.flatMap((m) => [d.home[m].maker, ...Object.keys(d.home[m].share)]))].sort((a, b) => (a === 'Others') - (b === 'Others') || seen(b) - seen(a) || a.localeCompare(b));
  const lean = home.map((m) => { const who = d.home[m].maker, own = d.home[m].share[who] || 0; return { m, who, own, rest: theirs(who) }; }).sort((a, b) => (b.own - b.rest) - (a.own - a.rest));
  const fans = lean.filter((x) => x.own - x.rest >= 10), never = lean.filter((x) => !x.own);
  const byMaker = [...home].sort((a, b) => makers.indexOf(d.home[a].maker) - makers.indexOf(d.home[b].maker) || modelName(a).localeCompare(modelName(b)));

  const share = (m, n) => (d.alike[m][n][1] >= 100 ? d.alike[m][n][0] / d.alike[m][n][1] : null);
  const order = neighbors(d.models, share), pairs = order.flatMap((m, i) => order.slice(i + 1).map((n) => [share(m, n), m, n])).filter((p) => p[0] !== null).sort((a, b) => b[0] - a[0]);
  const steady = d.models.filter((m) => d.steady[m][1] >= 100).map((m) => [d.steady[m][0] / d.steady[m][1], m]).sort((a, b) => b[0] - a[0]);
  const late = (list) => d.models.filter((m) => !list.includes(m)), waiting = (list) => (late(list).length ? ` ${and(late(list).map(modelName))} ${late(list).length > 1 ? 'have' : 'has'} too few answers so far.` : '');
  const tint = (v) => `style="--v:${Math.max(0, Math.min(60, v))}%;--c:var(--bar)"`;

  show('Charts', `
    <h1>Charts</h1>
    <p class="lede">${d.models.length} AI models, ${qs.length} buying questions, ${qs.reduce((t, q) => t + q.answers, 0).toLocaleString('en-US')} scored answers.</p>
    ${collecting(wid) ? `<p class="muted small">${esc(collecting(wid))}</p>` : ''}
    ${Object.keys(all).length > 1 ? `<div class="controls">${roundPicker(all, wid)}</div>` : ''}

    <section class="chart"><h2>How much do AIs agree?</h2>
      <p>Each column is a question and each row is a model. The stronger the color, the more often that model picks what most AIs pick first. ${sure.length ? `On ${sure.length} of ${qs.length} questions every answer names the same product, such as ${esc(and(sure.slice(0, 3).map((q) => `${q.favorite} (${name(q.id)})`)))}. ` : ''}On ${half}, no product is the first choice in even half of the answers.</p>
      <div class="wall"><div class="names">${rows.map((m) => `<span>${esc(modelName(m))}</span>`).join('')}</div><div class="plot" id="wall"></div><div class="ends">${rows.map((m) => `<span>${whole(total[m])}</span>`).join('')}</div></div>
      <p class="legend">Answers that pick the overall favorite: ${[0, 0.25, 0.5, 0.75, 1].map((v) => `<span><i style="background:${shade(v)}"></i>${whole(v)}</span>`).join('')}<span><i class="none"></i>Not asked yet</span></p>
      <p class="muted small">The number on the right is the model's average. Select a cell to open the question. The favorite is the product named first most often. It is also the #1 by score on ${qs.filter((q) => q.leads).length} of ${qs.length} questions.</p></section>

    <section class="chart"><h2>Where do they agree?</h2>
      <p>Each dot is a question. Further right means more answers name the same product first. AIs agree most on ${esc(topics[0].topic.toLowerCase())} and least on ${esc(topics.at(-1).topic.toLowerCase())}.</p>
      <div class="strips"><div class="names" id="topics">${topics.map((t) => `<span>${esc(t.topic)}</span>`).join('')}</div><div class="plot" id="strips"></div></div>
      <p class="muted small">The line in each row is that topic's middle question. Select a dot to open the question.</p>
      <details class="numbers"><summary>All ${qs.length} questions as a table</summary><div class="scroll"><table><thead><tr><th scope="col">Question</th><th scope="col">Topic</th><th scope="col">Most common first choice</th><th scope="col" class="n">Named first in</th></tr></thead><tbody>${qs.map((q) => `<tr><th scope="row"><a href="${link('categories', { cat: q.id })}">${esc(name(q.id))}</a></th><td>${esc(catById(q.id).group_name)}</td><td>${esc(q.favorite)}</td><td class="n">${whole(q.share)} <span class="muted small">${q.first} of ${q.answers}</span></td></tr>`).join('')}</tbody></table></div></details></section>

    ${home.length ? `<section class="chart"><h2>Does an AI recommend its own maker?</h2>
      <p>${d.home_questions} questions ask which AI model to use. ${fans.length ? `${esc(fans.map((x) => `${modelName(x.m)} names ${x.who} models first in ${Math.round(x.own)}% of answers; models from other makers do so in ${Math.round(x.rest)}%.`).join(' '))} The other ${home.length - fans.length} models show no lean that large.` : 'No model leans clearly toward its own maker.'}${never.length ? ` ${esc(and(never.map((x) => modelName(x.m))))} ${never.length > 1 ? 'have never put their own makers' : 'has never put its own maker'} first.` : ''}</p>
      <div class="scroll"><table class="heat"><thead><tr><th scope="col">Model asked</th>${makers.map((w) => `<th scope="col">${esc(w)}</th>`).join('')}</tr></thead><tbody>${byMaker.map((m) => `<tr><th scope="row">${esc(modelName(m))}</th>${makers.map((w) => { const v = d.home[m].share[w] || 0, own = d.home[m].maker === w; return `<td${own ? ' class="own"' : ''} ${tint(v)}>${v || own ? `${Math.round(v)}%` : ''}</td>`; }).join('')}</tr>`).join('')}</tbody></table></div>
      <p class="muted small">Share of answers that name one of the maker's models first, averaged over the questions. An outline marks the model's own maker. With ${d.home_questions} questions, small gaps can be chance, and a lean may mean a model knows its maker's products best.${waiting(home)}</p></section>` : ''}

    <section class="chart"><h2>Which AIs think alike?</h2>
      <p>How often two models share a first choice when asked the same question in the same words. ${pairs.length ? `${esc(modelName(pairs[0][1]))} and ${esc(modelName(pairs[0][2]))} agree most, ${whole(pairs[0][0])} of the time. ${esc(modelName(pairs.at(-1)[1]))} and ${esc(modelName(pairs.at(-1)[2]))} agree least, ${whole(pairs.at(-1)[0])}.` : ''}</p>
      <div class="scroll"><table class="heat"><thead><tr><th scope="col">Model</th>${order.map((m) => `<th scope="col">${esc(modelName(m))}</th>`).join('')}</tr></thead><tbody>${order.map((m) => `<tr><th scope="row">${esc(modelName(m))}</th>${order.map((n) => { const v = share(m, n); return `<td${m === n ? ' class="own"' : ''} ${v === null ? '' : tint((100 * v - 30) * 1.2)}>${v === null ? '<span class="muted">–</span>' : whole(v)}</td>`; }).join('')}</tr>`).join('')}</tbody></table></div>
      <p class="muted small">An outline marks a model compared with itself across the six wordings, which is about the most agreement to expect.</p></section>

    ${steady.length ? `<section class="chart"><h2>Does the wording change the answer?</h2>
      <p>Each question is asked six ways. ${esc(modelName(steady[0][1]))} keeps the same first choice through all six on ${whole(steady[0][0])} of questions, ${esc(modelName(steady.at(-1)[1]))} on ${whole(steady.at(-1)[0])}.</p>
      <div class="bars">${steady.map(([v, m]) => `<span>${esc(modelName(m))}</span><span class="track"><span class="bar" style="width:${100 * v}%"></span></span><b>${whole(v)}</b>`).join('')}</div>
      <p class="muted small">Share of questions with one first choice in every wording.${waiting(steady.map((x) => x[1]))}</p></section>` : ''}`);
  bindParams(params);

  const draw = () => {
    const a = document.getElementById('wall'), b = document.getElementById('strips');
    if (!a) return false;
    wall(a, data, rows, { name, open });
    const labels = document.getElementById('topics').children;
    strips(b, topics, { name, open }).forEach((t, i) => { labels[i].style.top = `${t.mid}px`; });
    return true;
  };
  draw();
  let width = innerWidth;
  const resized = () => { if (innerWidth === width) return; width = innerWidth; hideTip(); if (!draw()) removeEventListener('resize', resized); };
  addEventListener('resize', resized);
}
