// Set-picker prototype. Loaded after the page script, so it reuses its globals:
// PAYLOAD, ALL, DATA, state, setSubject, buildTabs, render, save, fresh, COLOR_OF, icon, allQs, subtitle.
(() => {
const V = document.documentElement.dataset.variant;
const SUBJ = PAYLOAD.subjects;
const root = document.documentElement;
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
document.querySelector('svg symbol').parentNode.insertAdjacentHTML('beforeend',
  '<symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></symbol>' +
  '<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h16"/></symbol>' +
  '<symbol id="i-grid" viewBox="0 0 24 24"><rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/></symbol>');

const cur = () => DATA[state.tab];
function stat(g){
  const gs = state.groups[g.slug]; let r = 0, w = 0;
  allQs(g).forEach(q => { const a = gs.answers[q.n]; if(!a) return; (q.open ? a === 'R' : a === q.ans) ? r++ : w++; });
  return {r, w, done: r + w};
}
const setHH = () => root.style.setProperty('--hh', document.querySelector('header').offsetHeight + 'px');

// Trigger in the header, replacing the subject switch and tab strip.
const trig = document.createElement('button');
trig.className = 'pk-trigger'; trig.setAttribute('aria-haspopup', 'dialog'); trig.setAttribute('aria-expanded', 'false');
document.querySelector('.top .brand').after(trig);
function paintTrigger(){
  const g = cur(), sn = SUBJ.find(s => s.id === g.subject).name;
  const lead = V === 'c' ? icon('menu') : V === 'd' ? icon('grid') : '<span class="dot"></span>';
  const tail = V === 'a' ? '<kbd>Ctrl K</kbd>' : icon('chev', 'i chev');
  trig.innerHTML = `${lead}<span class="s">${sn}</span><span class="sl">/</span><span class="n">${g.name}</span>${tail}`;
}
paintTrigger(); setHH();

// Overlay
const ov = document.createElement('div');
ov.className = 'pk'; ov.hidden = true;
const title = {a:'', b:'', c:'Study sets', d:'Study sets'}[V];
ov.innerHTML = `<div class="pk-scrim"></div>
  <div class="pk-panel" role="dialog" aria-modal="true" aria-label="Choose a study set">
    <div class="pk-top">
      ${title ? `<h2 class="serif">${title}</h2>` : ''}
      <label class="pk-search">${icon('search')}<input type="search" placeholder="Search sets, topics, subjects" autocomplete="off" spellcheck="false"></label>
      ${V === 'a' ? '<kbd class="pk-esc">Esc</kbd>' : `<button class="iconbtn pk-x" aria-label="Close">${icon('x')}</button>`}
    </div>
    <div class="pk-body"></div>
    ${V === 'a' ? '<div class="pk-foot"><span><kbd>↑</kbd><kbd>↓</kbd> move</span><span><kbd>Enter</kbd> open</span><span><kbd>Esc</kbd> close</span></div>' : ''}
  </div>`;
document.body.append(ov);
const body = ov.querySelector('.pk-body'), input = ov.querySelector('input');

function item(g){
  const s = stat(g), [col, soft] = COLOR_OF[g.slug], sname = SUBJ.find(x => x.id === g.subject).name;
  const pct = Math.round(s.done / g.count * 100), acc = s.done ? Math.round(s.r / s.done * 100) : null;
  const meta = `${g.count} ${g.open ? 'problems' : 'Qs'}${g.cards ? ` · ${g.cards} cards` : ''}`;
  const prog = !s.done ? 'Not started' : s.done === g.count ? `Done · ${acc}% right` : `${pct}% done · ${acc}% right`;
  return `<button class="pk-item${g === cur() ? ' is-cur' : ''}" data-slug="${g.slug}"
      data-q="${esc((g.name + ' ' + subtitle(g) + ' ' + sname).toLowerCase())}" style="--gc:${col};--gc-soft:${soft}">
    <span class="dot"></span><span class="nm">${g.name}</span><span class="sub">${esc(subtitle(g))}</span>
    <span class="ct">${meta}</span><span class="pct">${prog}</span>
    <span class="pk-bar"><i class="g" style="width:${s.r / g.count * 100}%"></i><i class="b" style="width:${s.w / g.count * 100}%"></i></span>
  </button>`;
}
function build(){
  let html = '';
  if(V === 'd'){
    const going = ALL.filter(g => { const s = stat(g); return s.done > 0 && s.done < g.count; });
    if(going.length) html += `<section class="pk-grp pk-cont"><h3 class="pk-h">Continue</h3><div class="pk-list">${going.map(item).join('')}</div></section>`;
  }
  SUBJ.forEach(s => {
    const gs = ALL.filter(g => g.subject === s.id);
    html += `<section class="pk-grp"><h3 class="pk-h">${s.name}<span>${gs.length}</span></h3><div class="pk-list">${gs.map(item).join('')}</div></section>`;
  });
  body.innerHTML = html + '<p class="pk-empty" hidden>No sets match.</p>';
}

let act = null;
const visible = () => [...body.querySelectorAll('.pk-item')].filter(e => !e.hidden && !e.closest('.pk-grp').hidden);
function setAct(el){
  if(act) act.classList.remove('act');
  act = el || null;
  if(act){ act.classList.add('act'); act.scrollIntoView({block:'nearest'}); }
}
input.oninput = () => {
  const words = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  body.querySelectorAll('.pk-item').forEach(el => el.hidden = !words.every(w => el.dataset.q.includes(w)));
  body.querySelectorAll('.pk-grp').forEach(sec => sec.hidden = (words.length && sec.classList.contains('pk-cont')) || ![...sec.querySelectorAll('.pk-item')].some(e => !e.hidden));
  body.querySelector('.pk-empty').hidden = visible().length > 0;
  setAct(words.length ? visible()[0] : null);
};

const isOpen = () => ov.classList.contains('on');
function open(){
  setHH(); build(); input.value = ''; ov.hidden = false; root.classList.add('pk-lock');
  trig.setAttribute('aria-expanded', 'true');
  requestAnimationFrame(() => {
    ov.classList.add('on');
    const c = body.querySelector('.pk-grp:not(.pk-cont) .is-cur');
    if(c) c.scrollIntoView({block:'center'});
    if(!matchMedia('(hover: none)').matches) input.focus({preventScroll:true});
  });
}
function close(){
  ov.classList.remove('on'); root.classList.remove('pk-lock'); trig.setAttribute('aria-expanded', 'false'); setAct(null);
  setTimeout(() => { if(!isOpen()) ov.hidden = true; }, 260);
}
function go(slug){
  const g = ALL.find(x => x.slug === slug);
  close();
  if(!g || g === cur()) return;
  state.scroll[cur().slug] = Math.round(scrollY);
  if(state.subject !== g.subject){ setSubject(g.subject); buildTabs(); }
  state.tab = DATA.indexOf(g); state.tabBy[state.subject] = state.tab;
  fresh = null; save(); render(); paintTrigger(); setHH();
  scrollTo(0, state.scroll[slug] || 0);
}

trig.onclick = () => isOpen() ? close() : open();
ov.querySelector('.pk-scrim').onclick = close;
ov.querySelector('.pk-x')?.addEventListener('click', close);
body.onclick = e => { const b = e.target.closest('.pk-item'); if(b) go(b.dataset.slug); };

addEventListener('keydown', e => {
  const k = e.key, typing = /input|textarea|select/i.test(e.target.tagName);
  const combo = (e.ctrlKey || e.metaKey) && k.toLowerCase() === 'k';
  if(!isOpen()){
    if(combo || (k === '/' && !typing)){ e.preventDefault(); e.stopImmediatePropagation(); open(); }
    return;
  }
  e.stopImmediatePropagation(); // keep A–D / F / N from answering questions behind the overlay
  if(k === 'Escape' || combo){ e.preventDefault(); close(); }
  else if(k === 'ArrowDown' || k === 'ArrowUp'){
    e.preventDefault();
    const v = visible(); let i = v.indexOf(act);
    i = k === 'ArrowDown' ? Math.min(v.length - 1, i + 1) : Math.max(0, i - 1);
    setAct(v[i]);
  }
  else if(k === 'Enter' && act){ e.preventDefault(); go(act.dataset.slug); }
}, true);
addEventListener('resize', setHH);

// Prototype-only switcher between designs.
const names = {a:'Command palette', b:'Mega menu', c:'Side drawer', d:'Launcher'};
const vs = document.createElement('div'); vs.className = 'vs';
vs.innerHTML = '<span>Design</span>' + Object.entries(names).map(([k, n]) =>
  `<a href="${k}.html" title="${n}" aria-current="${k === V}">${k.toUpperCase()}<em>${n}</em></a>`).join('');
document.body.append(vs);
})();
