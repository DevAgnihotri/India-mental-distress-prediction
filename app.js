/* WELLBEING INDIA — state + district choropleth forecaster on real boundaries. Vanilla JS, no dependencies, works offline. */
const MODELS = Object.freeze({
  state: Object.freeze({ intercept: META.state.intercept, depCoef: META.state.depression, finCoef: META.state.hardship }),
  district: Object.freeze({ intercept: META.district.intercept, depCoef: META.district.depression, finCoef: META.district.hardship }),
});
const predict = (mode, dep, fin) => MODELS[mode].intercept + MODELS[mode].depCoef * dep + MODELS[mode].finCoef * fin;
const DEFAULT_ABBR = 'MH';
const $ = id => document.getElementById(id);
const sgn = v => (v >= 0 ? '+' : '') + v.toFixed(2);
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

/* ---- credit line from site.js ---- */
document.querySelectorAll('[data-site]').forEach(el => { el.textContent = SITE[el.dataset.site] || ''; });
const proj = SITE.project || '';
const projLi = $('project-li');
if (projLi) projLi.hidden = !proj;
const projFoot = $('project-foot');
if (projFoot) projFoot.textContent = proj ? ` · ${proj}` : '';

/* ---- fill numbers from META so text can never drift from the model ---- */
const getPath = (o, p) => p.split('.').reduce((a, k) => a?.[k], o);
document.querySelectorAll('[data-m]').forEach(el => {
  let v = getPath(META, el.dataset.m);
  if (typeof v !== 'number') return;
  if (el.dataset.pct) v *= 100;
  el.textContent = el.dataset.f !== undefined ? v.toFixed(+el.dataset.f) : v.toLocaleString('en-IN');
});
const eqn = m => `${m.intercept.toFixed(3)} + ${m.depCoef.toFixed(3)} · dep + ${m.finCoef.toFixed(3)} · hard`;
$('district-eqn').textContent = eqn(MODELS.district);

/* ---- data indexes ---- */
const GROUPS = new Map();
for (const d of DISTRICTS) { if (!GROUPS.has(d.abbr)) GROUPS.set(d.abbr, []); GROUPS.get(d.abbr).push(d); }
for (const list of GROUPS.values()) list.sort((a, b) => a.name.localeCompare(b.name));
const STATE_PRED = new Map(STATES.map(s => [s.abbr, predict('state', s.depression, s.hardship)]));

/* ---- colour ramp (sage → gold → wine), scaled to the data ---- */
const vals = [...DISTRICTS.map(d => d.distress_predicted), ...STATE_PRED.values()].sort((a, b) => a - b);
const LO = Math.floor(vals[Math.floor(vals.length * 0.03)]), HI = Math.ceil(vals[Math.floor(vals.length * 0.97)]);
['lg0', 'lg1', 'lg2', 'lg3'].forEach((id, i) => { $(id).textContent = (i === 3 ? HI + '+' : (LO + (HI - LO) * i / 3).toFixed(1)); });
function ramp(t) {
  t = clamp(t, 0, 1);
  const s = [[0, [61, 107, 61]], [0.5, [185, 168, 90]], [1, [142, 42, 35]]];
  const [a, b] = t <= 0.5 ? [s[0], s[1]] : [s[1], s[2]];
  const u = (t - a[0]) / (b[0] - a[0]);
  return [0, 1, 2].map(k => Math.round(a[1][k] + (b[1][k] - a[1][k]) * u));
}
const colorOf = v => { const c = ramp((v - LO) / (HI - LO)); return `rgb(${c[0]}, ${c[1]}, ${c[2]})`; };
const inkOn = v => { const t = (v - LO) / (HI - LO); return t < 0.22 || t > 0.62 ? '#f4ede0' : '#2a2418'; };

/* ---- state refs ---- */
let mode = 'state', curDistrict = null, selectedEl = null;
const $sel = $('state-select'), $dsel = $('county-select'), $dep = $('depression'), $fin = $('financial');
const R = META.ranges;
$dep.min = 0; $dep.max = Math.ceil(R.depression[1]) + 1;
$fin.min = (Math.floor(R.hardship[0] * 2) / 2 - 0.5).toFixed(1); $fin.max = (Math.ceil(R.hardship[1] * 2) / 2 + 0.5).toFixed(1);
$('dep-min').textContent = $dep.min; $('dep-max').textContent = $dep.max; $('fin-min').textContent = $fin.min; $('fin-max').textContent = $fin.max;

const rec = () => mode === 'state' ? STATES_BY_ABBR[$sel.value] : DISTRICTS_BY_ID[curDistrict];
const label = r => mode === 'state' ? r.name : `${r.name}, ${r.abbr}`;
const options = items => items.map(([v, t]) => { const o = document.createElement('option'); o.value = v; o.textContent = t; return o; });

function fillStates(pref) {
  const list = mode === 'state' ? STATES : STATES.filter(s => GROUPS.has(s.abbr));
  const pick = list.some(s => s.abbr === pref) ? pref : list[0].abbr;
  $sel.replaceChildren(...options(list.slice().sort((a, b) => a.name.localeCompare(b.name)).map(s => [s.abbr, s.name])));
  $sel.value = pick; return pick;
}
function fillDistricts(abbr, pref) {
  const list = GROUPS.get(abbr) || [];
  curDistrict = list.some(d => d.id === pref) ? pref : list[0]?.id;
  $dsel.replaceChildren(...options(list.map(d => [d.id, d.name]))); $dsel.value = curDistrict; return curDistrict;
}

/* ---- tweened prediction number ---- */
let tFrom = 0, tTo = 0, tStart = 0;
const ease = t => 1 - Math.pow(1 - t, 3);
function tween(target) { tFrom = parseFloat($('prediction').textContent) || target; tTo = target; tStart = performance.now(); requestAnimationFrame(step); }
function step(now) { const t = Math.min(1, (now - tStart) / 320); $('prediction').textContent = (tFrom + (tTo - tFrom) * ease(t)).toFixed(2); if (t < 1) requestAnimationFrame(step); }

function recompute() {
  const dep = +$dep.value, fin = +$fin.value, p = predict(mode, dep, fin), r = rec();
  $('depression-out').textContent = dep.toFixed(2); $('financial-out').textContent = fin.toFixed(2);
  tween(p);
  if (r) { $('actual-out').textContent = r.distress_actual.toFixed(1); $('residual-out').textContent = sgn(p - r.distress_actual); $('map-selected-label').textContent = `${label(r)} — ${p.toFixed(2)}%`; }
  const pool = mode === 'state' ? STATES : DISTRICTS;
  $('vsavg-out').textContent = sgn(p - pool.reduce((s, x) => s + x.distress_actual, 0) / pool.length);
  selectedEl?.setAttribute('fill', colorOf(p));
}
function applyRecord(r) {
  if (!r) return;
  $('state-display').textContent = label(r);
  $dep.value = clamp(r.depression, +$dep.min, +$dep.max).toFixed(3);
  $fin.value = clamp(r.hardship, +$fin.min, +$fin.max).toFixed(3);
  recompute();
}
const applyState = abbr => { $sel.value = abbr; select(abbr); applyRecord(STATES_BY_ABBR[abbr]); };
const applyDistrict = id => { curDistrict = id; $dsel.value = id; select(id); applyRecord(DISTRICTS_BY_ID[id]); };

function select(key) {
  selectedEl?.classList.remove('is-selected');
  selectedEl = document.querySelector(`#cartogram svg [data-key="${key}"]`);
  if (selectedEl) { selectedEl.classList.add('is-selected'); selectedEl.parentNode.appendChild(selectedEl); }
  document.querySelectorAll('.ut-chip').forEach(c => c.classList.toggle('is-selected', c.dataset.key === String(key)));
}

/* ---- boards ---- */
function renderBoards() {
  const dm = mode === 'district';
  const rows = (dm ? DISTRICTS.map(d => ({ ...d, p: d.distress_predicted })) : STATES.map(s => ({ ...s, p: STATE_PRED.get(s.abbr) }))).sort((a, b) => b.p - a.p);
  const scope = dm ? 'district' : 'state / UT';
  $('burden-scope-label').textContent = dm ? 'District-level ranking' : 'State-level ranking';
  $('board-high-title').textContent = `Highest predicted ${scope} distress`;
  $('board-low-title').textContent = `Lowest predicted ${scope} distress`;
  $('board-high').classList.add('board--high'); $('board-low').classList.add('board--low');
  const row = (r, i) => {
    const li = document.createElement('li'); li.className = 'board__row';
    const mk = (c, t) => { const s = document.createElement('span'); s.className = c; s.textContent = t; return s; };
    li.append(mk('board__rank', String(i + 1).padStart(2, '0')), mk('board__name', r.name), mk('board__abbr', r.abbr), mk('board__value', r.p.toFixed(2) + '%'));
    li.addEventListener('click', () => { if (dm) { $sel.value = r.abbr; fillDistricts(r.abbr, r.id); applyDistrict(r.id); } else applyState(r.abbr); });
    return li;
  };
  $('board-high').replaceChildren(...rows.slice(0, 6).map(row));
  $('board-low').replaceChildren(...rows.slice(-6).reverse().map(row));
}

/* ---- map (inline SVG from real boundaries in india-map.js) ---- */
const NS = 'http://www.w3.org/2000/svg', mount = $('cartogram'), tip = $('map-tooltip');
const svgEl = (tag, attrs) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };
function showTip(ev, title, line) {
  tip.hidden = false; tip.replaceChildren();
  const h = document.createElement('strong'); h.textContent = title; const s = document.createElement('span'); s.textContent = line; tip.append(h, s);
  const b = mount.getBoundingClientRect(); tip.style.left = `${ev.clientX - b.left}px`; tip.style.top = `${ev.clientY - b.top - 6}px`;
}
const bindTip = (el, title, line, onClick) => {
  el.addEventListener('pointerenter', ev => showTip(ev, title, line)); el.addEventListener('pointermove', ev => showTip(ev, title, line));
  el.addEventListener('pointerleave', () => { tip.hidden = true; }); el.addEventListener('click', onClick);
};
const SMALL = ['DL', 'CH', 'GA', 'PY', 'LD', 'DD', 'SK', 'AN'];   /* too small to click comfortably: also offered as chips */
const chips = $('ut-chips');
function drawChips() {
  chips.replaceChildren(); chips.hidden = mode !== 'state'; if (mode !== 'state') return;
  for (const ab of SMALL) {
    const s = STATES_BY_ABBR[ab]; if (!s) continue;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'ut-chip'; b.dataset.key = ab;
    const sw = document.createElement('i'); sw.style.background = colorOf(STATE_PRED.get(ab));
    b.append(sw, `${s.name} · ${STATE_PRED.get(ab).toFixed(1)}`); b.addEventListener('click', () => applyState(ab)); chips.append(b);
  }
}
function drawMap() {
  mount.querySelector('svg')?.remove();
  const svg = svgEl('svg', { viewBox: MAP.viewBox, preserveAspectRatio: 'xMidYMid meet' });
  if (mode === 'state') {
    for (const s of STATES) {
      const d = MAP.states[s.abbr]; if (!d) continue; const p = STATE_PRED.get(s.abbr);
      const e = svgEl('path', { d, class: 'state-path', 'data-key': s.abbr, fill: colorOf(p), 'fill-rule': 'evenodd' });
      bindTip(e, s.name, `Predicted ${p.toFixed(2)}% · dataset ${s.distress_actual.toFixed(2)}%`, () => applyState(s.abbr)); svg.append(e);
    }
  } else {
    for (const id in MAP.districts) {
      const r = DISTRICTS_BY_ID[id], e = svgEl('path', { d: MAP.districts[id], 'fill-rule': 'evenodd' });
      if (r) {
        e.setAttribute('class', 'county-path'); e.setAttribute('data-key', id); e.setAttribute('fill', colorOf(r.distress_predicted));
        bindTip(e, `${r.name}, ${r.abbr}`, `Predicted ${r.distress_predicted.toFixed(2)}% · dataset ${r.distress_actual.toFixed(2)}%`,
          () => { $sel.value = r.abbr; fillDistricts(r.abbr, id); applyDistrict(id); });
      } else e.setAttribute('class', 'no-data');
      svg.append(e);
    }
    for (const ab in MAP.states) svg.append(svgEl('path', { d: MAP.states[ab], class: 'map-state-border' }));
  }
  mount.appendChild(svg); selectedEl = null; select(mode === 'state' ? $sel.value : curDistrict); drawChips();
}

/* ---- mode switching ---- */
const T = {
  state: { scope: 'Pick a state to begin', note: `Population-weighted state means · ${STATES.length} states/UTs`, step: 'Step 01 · Select a state or UT',
    map: 'Click a state or UT to forecast it', cov: 'Real state and UT boundaries. Small UTs are also listed as chips below the map.',
    help: 'Values prefill from the mock dataset. Nudge the inputs to explore counter-factual scenarios.', reset: '↺ Reset to dataset values for this state' },
  district: { scope: 'Choose a state and district', note: `Complete-case extension · ${DISTRICTS.length} districts`, step: 'Step 01 · Select a district',
    map: 'Click a district to forecast it', cov: 'Each polygon is a district (grey = no complete data). State borders drawn on top.',
    help: 'District values use complete cases only; districts missing any input are left out, never imputed.', reset: '↺ Reset to dataset values for this district' },
};
function setMode(m) {
  const prior = $sel.value || DEFAULT_ABBR; mode = m;
  document.querySelectorAll('[data-mode]').forEach(b => { const on = b.dataset.mode === m; b.classList.toggle('is-active', on); b.setAttribute('aria-pressed', String(on)); });
  const t = T[m], abbr = fillStates(prior);
  $('county-picker').hidden = m !== 'district';
  $('forecaster-scope-label').textContent = t.scope; $('mode-note').textContent = t.note; $('picker-step').textContent = t.step;
  $('map-mode-label').textContent = t.map; $('map-coverage-note').textContent = t.cov; $('state-helper').textContent = t.help; $('reset-state').textContent = t.reset;
  $('result-equation').textContent = eqn(MODELS[m]);
  renderBoards(); drawMap();
  if (m === 'district') applyDistrict(fillDistricts(abbr, curDistrict)); else applyState(abbr);
}

document.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', () => setMode(b.dataset.mode)));
$sel.addEventListener('change', () => mode === 'district' ? applyDistrict(fillDistricts($sel.value, curDistrict)) : applyState($sel.value));
$dsel.addEventListener('change', () => applyDistrict($dsel.value));
$dep.addEventListener('input', recompute); $fin.addEventListener('input', recompute);
$('reset-state').addEventListener('click', () => mode === 'district' ? applyDistrict(curDistrict) : applyState($sel.value));
setMode('state');
