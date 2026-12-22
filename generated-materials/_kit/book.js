{ // contents drawer, reading progress, copy buttons, spaced-repetition cards
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const KEY = 'book-' + (document.title.split(', ').pop() || 'x');
const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } };
const store = s => { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch { } };
const menu = $('#menu'), toc = $('#toc');
const toggle = v => { toc.classList.toggle('open', v); menu.setAttribute('aria-expanded', toc.classList.contains('open')); };
menu.onclick = () => toggle();
document.addEventListener('click', e => { if (!toc.contains(e.target) && e.target !== menu) toggle(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') toggle(false); });
const ch = $('main').dataset.ch, bar = $('.pg');
const marks = () => { const r = load().read || {}; $$('[data-ch]').forEach(a => a.tagName === 'A' && a.classList.toggle('done', !!r[a.dataset.ch])); };
marks();
addEventListener('scroll', () => {
  const h = document.documentElement, f = h.scrollTop / Math.max(1, h.scrollHeight - innerHeight);
  if (ch) bar.style.width = 100 * f + '%';
  if (ch && f > .95) { const s = load(); s.read = s.read || {}; if (!s.read[ch]) { s.read[ch] = 1; store(s); marks(); } }
}, { passive: true });
$$('.copy').forEach(b => b.onclick = () => navigator.clipboard.writeText($('pre.src', b.closest('.code')).textContent)
  .then(() => b.textContent = 'Copied', () => b.textContent = 'Select and copy').then(() => setTimeout(() => b.textContent = 'Copy', 1500)));

const GAPS = [1, 3, 7, 16, 35, 90], DAY = 864e5;
function wire(card, onDone) {
  const id = card.dataset.id, a = $('.a', card), act = document.createElement('div'); act.className = 'act'; card.append(act);
  const when = () => { const c = (load().cards || {})[id]; if (!c) return ''; const d = Math.ceil((c.due - Date.now()) / DAY); return d > 0 ? `Next review in ${d} day${d > 1 ? 's' : ''}` : 'Due now'; };
  const btn = (t, f) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.onclick = f; act.append(b); return b; };
  const rest = () => { act.replaceChildren(); a.hidden = true; btn('Show answer', show); const s = document.createElement('span'); s.textContent = when(); act.append(s); };
  const grade = ok => () => {
    const s = load(); s.cards = s.cards || {}; const box = ok ? Math.min((s.cards[id]?.box ?? -1) + 1, GAPS.length - 1) : 0;
    s.cards[id] = { box, due: Date.now() + (ok ? GAPS[box] * DAY : 6e5) }; store(s); onDone ? onDone(ok) : rest();
  };
  const show = () => { act.replaceChildren(); a.hidden = false; btn('Remembered', grade(true)).focus(); btn('Forgot', grade(false)); };
  rest();
}
$$('.card').forEach(c => wire(c));
const R = $('#review');
if (R) {
  const next = () => {
    const s = load().cards || {}, due = CARDS.filter(c => s[c.id] && s[c.id].due <= Date.now()), fresh = CARDS.filter(c => !s[c.id]);
    const c = due[0] || fresh[0], p = document.createElement('p'); p.className = 'hint';
    p.textContent = `${due.length} due, ${fresh.length} not started, ${CARDS.length - due.length - fresh.length} resting`;
    R.replaceChildren(p); if (!c) { const q = document.createElement('p'); q.textContent = 'Nothing is due. Come back tomorrow.'; R.append(q); return; }
    const d = document.createElement('div'); d.className = 'card'; d.dataset.id = c.id;
    d.innerHTML = `<p class="hint">Chapter ${c.n}</p><p class="q">${c.q}</p><div class="a" hidden>${c.a}</div>`; R.append(d); wire(d, next);
  };
  next();
}
}
