// Small shared library for interactive figures: FFT, colour maps, canvases, sliders.
const Lab = (() => {
  const W = {}, TAU = 2 * Math.PI;
  // In-place radix-2 FFT of complex data (re, im), length n = power of two, stride s, offset o
  const tw = {};
  function fft(re, im, n, o = 0, s = 1) {
    for (let i = 1, j = 0; i < n; i++) { let b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b;
      if (i < j) { const a = o + i * s, c = o + j * s; let t = re[a]; re[a] = re[c]; re[c] = t; t = im[a]; im[a] = im[c]; im[c] = t; } }
    const T = tw[n] ||= (() => { const c = new Float64Array(n / 2), q = new Float64Array(n / 2); for (let i = 0; i < n / 2; i++) { c[i] = Math.cos(TAU * i / n); q[i] = -Math.sin(TAU * i / n); } return [c, q]; })();
    for (let l = 2; l <= n; l <<= 1) { const h = l >> 1, d = n / l;
      for (let i = 0; i < n; i += l) for (let k = 0; k < h; k++) {
        const a = o + (i + k) * s, b = a + h * s, c = T[0][k * d], q = T[1][k * d], x = re[b] * c - im[b] * q, y = re[b] * q + im[b] * c;
        re[b] = re[a] - x; im[b] = im[a] - y; re[a] += x; im[a] += y; } }
  }
  const fft2 = (re, im, n) => { for (let y = 0; y < n; y++) fft(re, im, n, y * n, 1); for (let x = 0; x < n; x++) fft(re, im, n, x, n); };
  const ifft2 = (re, im, n) => { fft2(im, re, n); const k = 1 / (n * n); for (let i = 0; i < n * n; i++) { re[i] *= k; im[i] *= k; } };
  const shift = (a, n) => { const b = new a.constructor(n * n), h = n >> 1; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) b[((y + h) % n) * n + (x + h) % n] = a[y * n + x]; return b; };
  // |FFT|^2 of a pupil with amplitude A and phase P (radians), centred
  function psf(A, P, n) { const re = new Float64Array(n * n), im = new Float64Array(n * n);
    for (let i = 0; i < n * n; i++) if (A[i]) { re[i] = A[i] * (P ? Math.cos(P[i]) : 1); im[i] = P ? A[i] * Math.sin(P[i]) : 0; }
    fft2(re, im, n); for (let i = 0; i < n * n; i++) re[i] = re[i] * re[i] + im[i] * im[i]; return shift(re, n); }
  const convolve = (img, k, n) => { const ar = Float64Array.from(img), ai = new Float64Array(n * n), br = shift(k, n), bi = new Float64Array(n * n);
    fft2(ar, ai, n); fft2(br, bi, n); for (let i = 0; i < n * n; i++) { const x = ar[i] * br[i] - ai[i] * bi[i]; ai[i] = ar[i] * bi[i] + ai[i] * br[i]; ar[i] = x; } ifft2(ar, ai, n); return ar; };
  const ramp = (...st) => { const L = new Uint8ClampedArray(768); for (let i = 0; i < 256; i++) { const t = i / 255 * (st.length - 1), k = Math.min(st.length - 2, t | 0), f = t - k; for (let c = 0; c < 3; c++) L[i * 3 + c] = st[k][c] + f * (st[k + 1][c] - st[k][c]); } return L; };
  const maps = { glow: ramp([0, 0, 0], [27, 17, 64], [106, 36, 112], [200, 65, 63], [245, 154, 58], [255, 246, 216]), gray: ramp([0, 0, 0], [255, 255, 255]), div: ramp([60, 120, 240], [22, 26, 44], [240, 90, 84]) };
  const tmp = document.createElement('canvas');
  // Draw array a (w x h, row 0 at the bottom) scaled to the canvas
  function image(cv, a, w, h, { lo = 0, hi = null, map = 'glow', f = null, smooth = false, crop = null } = {}) {
    if (hi === null) { hi = -1e300; for (const v of a) if (v > hi) hi = v; }
    const [x0, y0, cw, chh] = crop || [0, 0, w, h], M = maps[map]; tmp.width = cw; tmp.height = chh;
    const g = tmp.getContext('2d'), d = g.createImageData(cw, chh);
    for (let y = 0; y < chh; y++) for (let x = 0; x < cw; x++) { const v = a[(y + y0) * w + x + x0]; let t = (v - lo) / (hi - lo); t = t < 0 ? 0 : t > 1 ? 1 : t; if (f) t = f(t); const i = (Math.max(0, Math.min(1, t)) * 255 | 0) * 3, o = ((chh - 1 - y) * cw + x) * 4; if (v < -1e8) { d.data[o + 3] = 255; continue; } d.data[o] = M[i]; d.data[o + 1] = M[i + 1]; d.data[o + 2] = M[i + 2]; d.data[o + 3] = 255; }
    g.putImageData(d, 0, 0); const c = cv.getContext('2d'); c.imageSmoothingEnabled = smooth; c.drawImage(tmp, 0, 0, cv.width, cv.height);
  }
  const logf = dec => t => t <= 0 ? 0 : 1 + Math.log10(t) / dec;
  const rng = (s = 1) => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const gauss = r => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(TAU * r());
  const poisson = (m, r) => { if (m > 40) return Math.max(0, Math.round(m + Math.sqrt(m) * gauss(r))); const L = Math.exp(-m); let k = 0, p = 1; do { k++; p *= r(); } while (p > L); return k - 1; };
  function ui(root, name) {
    const mk = (t, c, p) => { const e = document.createElement(t); if (c) e.className = c; p.append(e); return e; };
    const cv = mk('div', 'cv st', root), ctl = mk('div', 'ctl', root), bt = mk('div', 'btns', root), rd = mk('div', 'read', root); rd.setAttribute('aria-live', 'off');
    let n = 0, queued = 0; const v = {}, U = { v, draw: () => { }, cols: k => cv.style.setProperty('--n', k) };
    U.update = () => { if (!queued) queued = requestAnimationFrame(() => { queued = 0; U.draw(); }); };
    U.canvas = (lab, w = 512, h = w, cls) => { const f = mk('figure', '', cv); mk('p', 'lab', f).textContent = lab; const c = mk('canvas', cls, f); c.width = w; c.height = h; c.setAttribute('role', 'img'); c.setAttribute('aria-label', lab); return c; };
    U.slider = (k, lab, min, max, step, val, fmt = x => x) => { const l = mk('label', '', ctl); mk('span', '', l).textContent = lab; const o = mk('output', '', l), i = mk('input', '', l);
      i.type = 'range'; i.id = `${name}-${k}`; i.min = min; i.max = max; i.step = step; i.value = val; l.htmlFor = i.id; const set = () => { v[k] = +i.value; o.textContent = fmt(v[k]); }; set(); i.oninput = () => { set(); U.update(k); U.on?.(k); };
      U['set_' + k] = x => { i.value = x; set(); }; return i; };
    U.choice = (k, opts, val, cb) => { v[k] = val; const bs = opts.map(([id, t]) => { const b = mk('button', '', bt); b.type = 'button'; b.textContent = t; b.onclick = () => { v[k] = id; mark(); cb ? cb(id) : U.update(); }; return [id, b]; }); const mark = () => bs.forEach(([id, b]) => b.setAttribute('aria-pressed', id === v[k])); mark(); U['set_' + k] = x => { v[k] = x; mark(); }; };
    U.button = (t, f) => { const b = mk('button', '', bt); b.type = 'button'; b.textContent = t; b.onclick = f; return b; };
    U.read = o => rd.replaceChildren(...Object.entries(o).map(([k, x]) => { const s = document.createElement('span'); s.textContent = k; const b = document.createElement('b'); b.textContent = x; s.append(b); return s; }));
    // animation that runs only while the figure is on screen
    U.loop = f => { let on = false, id = 0; const step = t => { if (!on) return; f(t); id = requestAnimationFrame(step); }; new IntersectionObserver(e => { const w = e[e.length - 1].isIntersecting; if (w && !on) { on = true; id = requestAnimationFrame(step); } if (!w) { on = false; cancelAnimationFrame(id); } }).observe(root); };
    return U;
  }
  const pen = c => { const g = c.getContext('2d'); g.clearRect(0, 0, c.width, c.height); g.lineWidth = 2; g.lineJoin = 'round'; g.font = '500 15px Archivo, sans-serif'; return g; };
  const COL = { ink: '#e9e9ee', mute: '#a9acb8', line: '#373a48', blue: '#7aa5ff', red: '#ff7d77', teal: '#3ec4ae', gold: '#e6ab3c', violet: '#b195f5' };
  addEventListener('DOMContentLoaded', () => document.querySelectorAll('[data-w]').forEach(root => {
    const go = () => { const n = root.dataset.w; if (!W[n]) throw Error('no widget ' + n); root.replaceChildren(); const U = ui(root, n); W[n](U, root); U.draw(); };
    const io = new IntersectionObserver(e => { if (e.some(x => x.isIntersecting)) { io.disconnect(); go(); } }, { rootMargin: '600px' }); io.observe(root);
  }));
  return { W, fft, fft2, ifft2, shift, psf, convolve, image, logf, rng, gauss, poisson, pen, COL, TAU };
})();

{
const { W, pen, COL } = Lab;
// Two lenses: drag the focal lengths, watch magnification and exit pupil
W.telescope = U => {
  U.cols(1); const c = U.canvas('Two stars, red and blue, seen through an objective (left) and an eyepiece', 1100, 380);
  U.slider('D', 'Aperture', 50, 400, 10, 200, x => x + ' mm'); U.slider('fo', 'Objective focal length', 500, 3000, 50, 1500, x => x + ' mm');
  U.slider('fe', 'Eyepiece focal length', 4, 40, 1, 20, x => x + ' mm'); U.slider('th', 'Angle between the stars', 0, 60, 1, 15, x => x + '′');
  U.draw = () => {
    const { D, fo, fe, th } = U.v, g = pen(c), y0 = 190, x0 = 70, sx = 860 / 3040, fE = Math.max(fe * 4, 24) * sx * 1.6, xf = x0 + fo * sx + 120, xe = xf + fE, h = D * .36;
    const lens = (x, hh, w) => { g.beginPath(); g.moveTo(x, y0 - hh); g.quadraticCurveTo(x + w, y0, x, y0 + hh); g.quadraticCurveTo(x - w, y0, x, y0 - hh); g.fillStyle = '#2a3b5e'; g.fill(); g.strokeStyle = COL.blue; g.stroke(); };
    const tilt = th * .9;
    for (const [col, t] of [[COL.blue, 0], [COL.red, tilt]]) { g.strokeStyle = col; g.lineWidth = 1.6; for (const k of [-1, -.5, 0, .5, 1]) {
      const a = k * h, slope = (t - a) / (xf - x0), ye = a + slope * (xe - x0), out = slope - ye / fE; g.beginPath(); g.moveTo(0, y0 + a - t / (xf - x0) * x0); g.lineTo(x0, y0 + a); g.lineTo(xe, y0 + ye); const X = 1100; g.lineTo(X, y0 + ye + out * (X - xe)); g.stroke(); } }
    g.lineWidth = 2; lens(x0, h + 8, 16); lens(xe, Math.max(26, h * fE / (xf - x0) + tilt * 1.3 + 14), 9);
    g.fillStyle = COL.mute; g.fillText('focus', xf - 20, y0 + 175);
    const M = fo / fe, ep = D / M; U.read({ 'Magnification': M.toFixed(0) + '×', 'Focal ratio': 'f/' + (fo / D).toFixed(1), 'Exit pupil': ep.toFixed(1) + ' mm' + (ep > 7 ? ' (wider than your eye: light lost)' : ep < .5 ? ' (too thin: dim, empty)' : ''), 'Stars appear apart by': (th * M / 60).toFixed(1) + '°', 'Useful limit': '≈ ' + 2 * D + '×' });
  };
};
// Conic mirror spot diagram
W.conic = U => {
  const a = U.canvas('Rays crossing near the focus'), b = U.canvas('Spot on the detector');
  U.slider('K', 'Conic constant K (0 sphere, −1 parabola)', -2, .5, .01, 0, x => x.toFixed(2)); U.slider('F', 'Focal ratio', 1.5, 10, .1, 4, x => 'f/' + x.toFixed(1)); U.slider('q', 'Star off axis by', 0, 1800, 30, 0, x => (x / 60).toFixed(1) + '′');
  U.draw = () => {
    const { K, F, q } = U.v, R = 2 * F, f = F, t = q / 206265, pts = [], rays = [];
    const go = (x, y) => { const s2 = x * x + y * y, z = s2 / (R * (1 + Math.sqrt(1 - (1 + K) * s2 / R / R))); let n = [x, y, (1 + K) * z - R], l = Math.hypot(...n); n = n.map(v => v / l); const d = [Math.sin(t), 0, -Math.cos(t)], dn = d[0] * n[0] + d[2] * n[2], o = d.map((v, i) => v - 2 * dn * n[i]), s = (f - z) / o[2]; return [x + s * o[0], y + s * o[1], o[0] / o[2]]; };
    for (let i = 0; i < 26; i++) for (let j = 0; j < 44; j++) { const r = .5 * Math.sqrt((i + .5) / 26), p = j / 44 * Lab.TAU; pts.push(go(r * Math.cos(p), r * Math.sin(p))); }
    for (let i = -10; i <= 10; i++) rays.push(go(i / 20, 0));
    const mx = pts.reduce((s, p) => s + p[0], 0) / pts.length, my = pts.reduce((s, p) => s + p[1], 0) / pts.length, rms = Math.sqrt(pts.reduce((s, p) => s + (p[0] - mx) ** 2 + (p[1] - my) ** 2, 0) / pts.length) / f * 206265;
    let g = pen(b), ext = 1; const need = Math.max(1, ...pts.map(p => Math.hypot(p[0] - mx, p[1] - my) / f * 206265)); for (const e of [2, 5, 10, 30, 100, 300, 1000, 3000]) { ext = e; if (need < e) break; }
    g.fillStyle = COL.gold; for (const p of pts) g.fillRect(256 + (p[0] - mx) / f * 206265 / ext * 240 - 1.3, 256 - (p[1] - my) / f * 206265 / ext * 240 - 1.3, 2.6, 2.6);
    g.strokeStyle = COL.line; g.beginPath(); g.arc(256, 256, 240 / ext, 0, 7); g.stroke(); g.fillStyle = COL.mute; g.fillText(`full width ${2 * ext}″`, 14, 496);
    g = pen(a); g.strokeStyle = COL.red; g.lineWidth = 1.3; const span = Math.max(ext / 206265 * f * 1.4, 1e-6) * F * 1.6; for (const r of rays) { g.beginPath(); for (const s of [-1, 1]) { const x = r[0] + s * span * r[2]; g.lineTo(256 + (x - mx) / (span / F / 1.6) * 230, 256 - s * 256); } g.stroke(); }
    g.strokeStyle = COL.blue; g.lineWidth = 2; g.beginPath(); g.moveTo(20, 256); g.lineTo(492, 256); g.stroke(); g.fillStyle = COL.mute; g.fillText('detector', 20, 246);
    U.read({ 'rms blur': rms < .005 ? '0.00″' : rms.toFixed(2) + '″', 'Compared with 1″ of seeing': rms < 1 ? 'hidden' : 'visible' });
  };
};
const N = 256;
const hex = (x, y) => { const P = .406, q = P / 2 * .96; for (let a = -2; a <= 2; a++) for (let b = -2; b <= 2; b++) { if (Math.max(Math.abs(a), Math.abs(b), Math.abs(a + b)) > 2 || (!a && !b)) continue; const u = x - P * .866 * b, v = y - P * (a + b / 2); if (Math.abs(v) < q && Math.abs(u * .866 + v / 2) < q && Math.abs(u * .866 - v / 2) < q) return 1; } return 0; };
const SH = { disc: (x, y, r) => r <= 1, obstructed: (x, y, r) => r <= 1 && r > .33 && Math.abs(x) > .025 && Math.abs(y) > .025, jwst: hex, square: (x, y) => Math.abs(x) < .8 && Math.abs(y) < .8, triangle: (x, y) => y > -.5 && y < 1 - 1.732 * Math.abs(x), two: (x, y) => Math.hypot(Math.abs(x) - .75, y) < .2, golay: (x, y) => [[0, .8], [-.75, -.35], [.75, -.35], [.3, .1]].some(([a, b]) => Math.hypot(x - a, y - b) < .17) };
const fill = f => { const A = new Float64Array(N * N), R = N / 8; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = (i - N / 2) / R, y = (j - N / 2) / R; if (Math.abs(x) <= 1.2 && Math.abs(y) <= 1.2 && f(x, y, Math.hypot(x, y))) A[j * N + i] = 1; } return A; };
// Paint any aperture, see the star it makes
W.aperture = U => {
  let A = fill(SH.jwst); const w = 80, o = (N - w) / 2; const a = U.canvas('Aperture: draw on it', 512, 512, 'draw'), b = U.canvas('Image of a star, log brightness');
  const sum = () => A.reduce((s, v) => s + v, 0);
  U.choice('s', [['disc', 'Disc'], ['obstructed', 'Hubble-like'], ['jwst', 'JWST'], ['square', 'Square'], ['triangle', 'Triangle'], ['two', 'Two holes'], ['golay', 'Four holes']], 'jwst', k => { A = fill(SH[k]); U.update(); });
  U.choice('m', [[1, 'Brush: add glass'], [0, 'Brush: block']], 0); U.button('Clear all', () => { A.fill(0); U.update(); });
  U.slider('b', 'Brush size', 1, 12, 1, 3); U.slider('dec', 'Faintest level shown', 1, 5, .5, 3.5, x => '1 / ' + Math.round(10 ** x).toLocaleString());
  let down = false; const paint = e => { const r = a.getBoundingClientRect(), x = o + (e.clientX - r.left) / r.width * w, y = o + (1 - (e.clientY - r.top) / r.height) * w, q = U.v.b; for (let j = -q; j <= q; j++) for (let i = -q; i <= q; i++) if (i * i + j * j <= q * q) { const X = Math.floor(x + i), Y = Math.floor(y + j); if (X >= o && X < o + w && Y >= o && Y < o + w) A[Y * N + X] = U.v.m; } U.update(); };
  a.onpointerdown = e => { down = true; a.setPointerCapture(e.pointerId); paint(e); }; a.onpointermove = e => down && paint(e); a.onpointerup = a.onpointercancel = () => down = false;
  U.draw = () => { Lab.image(a, A, N, N, { hi: 1.25, map: 'gray', crop: [o, o, w, w] }); const p = Lab.psf(A, null, N); Lab.image(b, p, N, N, { f: Lab.logf(U.v.dec), crop: [64, 64, 128, 128] }); const s = sum(); U.read({ 'Glass, relative to a full disc': (100 * s / (Math.PI * (N / 8) ** 2)).toFixed(0) + '%', 'Shown on the right': '32 λ/D across' }); };
};
// Two stars approaching
W.resolve = U => {
  const M = 129, a = U.canvas('What the camera records'), b = U.canvas('Brightness along the line joining them');
  U.slider('s', 'Separation', 0, 200, 1, 60, x => x + ' mas'); U.slider('D', 'Aperture', .5, 39, .1, 2.4, x => x.toFixed(1) + ' m'); U.slider('l', 'Wavelength', 300, 5000, 10, 550, x => x < 1000 ? x + ' nm' : (x / 1000).toFixed(2) + ' µm'); U.slider('p', 'Photons', 2, 7, .1, 5.5, x => Math.round(10 ** x).toLocaleString()); U.slider('c', 'Brightness of the second star', .01, 1, .01, 1, x => Math.round(x * 100) + '%');
  const J1 = x => { if (x < 8) { let t = x / 2, s = t, k = 1, z = t; while (Math.abs(z) > 1e-12 && k < 60) { z *= -(x * x / 4) / (k * (k + 1)); s += z; k++; } return s; } return Math.sqrt(2 / Math.PI / x) * (Math.cos(x - 2.35619449) - .375 / x * Math.sin(x - 2.35619449)); };
  const tab = new Float64Array(6000).map((_, i) => { const v = Math.PI * i / 150; return v ? (2 * J1(v) / v) ** 2 : 1; }), airy = q => { const i = Math.abs(q) * 150; return i < 5998 ? tab[i | 0] : 0; };
  U.draw = () => { const { s, D, l, p, c } = U.v, ld = l * 1e-9 / D * 206265e3, half = 200, I = new Float64Array(M * M); let tot = 0; const r = Lab.rng(5);
    for (let j = 0; j < M; j++) for (let i = 0; i < M; i++) { const x = (i / (M - 1) * 2 - 1) * half, y = (j / (M - 1) * 2 - 1) * half; tot += I[j * M + i] = airy(Math.hypot(x + s / 2, y) / ld) + c * airy(Math.hypot(x - s / 2, y) / ld); }
    const k = 10 ** p / tot; Lab.image(a, I.map(v => Lab.poisson(v * k, r)), M, M, { f: t => t ** .6 });
    const g = pen(b); const plot = (f, col, w) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); for (let i = 0; i <= 500; i++) { const x = (i / 250 - 1) * half; g.lineTo(6 + i, 480 - f(x) * 215); } g.stroke(); }; const f1 = x => airy((x + s / 2) / ld), f2 = x => c * airy((x - s / 2) / ld); plot(f1, COL.mute, 1.5); plot(f2, COL.mute, 1.5); plot(x => f1(x) + f2(x), COL.red, 3);
    const R = 1.22 * ld; U.read({ 'Rayleigh limit 1.22 λ/D': R.toFixed(R < 10 ? 1 : 0) + ' mas', 'Separation ÷ limit': (s / R).toFixed(2), 'Frame': '0.4″ across' }); };
};
// Zernike explorer
const Z = [['Defocus', (x, y, r2) => Math.sqrt(3) * (2 * r2 - 1)], ['Astigmatism', (x, y) => Math.sqrt(6) * (x * x - y * y)], ['Coma', (x, y, r2) => Math.sqrt(8) * (3 * r2 - 2) * x], ['Trefoil', (x, y) => Math.sqrt(8) * (x * x * x - 3 * x * y * y)], ['Spherical', (x, y, r2) => Math.sqrt(5) * (6 * r2 * r2 - 6 * r2 + 1)]];
W.zernike = U => {
  U.cols(3); const a = U.canvas('Wavefront error'), b = U.canvas('Star, in focus'), c = U.canvas('Contrast kept, coarse to fine');
  Z.forEach(([n], i) => U.slider('z' + i, n, -.5, .5, .01, i === 2 ? .12 : 0, x => x.toFixed(2) + ' waves rms'));
  const set = v => { v.forEach((x, i) => U['set_z' + i](x)); U.update(); }; U.button('Perfect', () => set([0, 0, 0, 0, 0])); U.button('Hubble, 1990', () => set([0, 0, 0, 0, .48])); U.button('Random mirror', () => set(Z.map(() => +((Math.random() - .5) * .3).toFixed(2))));
  const A = fill(SH.disc), ref = Lab.psf(A, null, N), pk = Math.max(...ref);
  const mtf = p => { const re = Lab.shift(p, N), im = new Float64Array(N * N); Lab.fft2(re, im, N); const o = []; for (let i = 0; i <= 64; i++) o.push(Math.hypot(re[i], im[i]) / re[0]); return o; }, m0 = mtf(ref);
  U.draw = () => { const P = new Float64Array(N * N), S = new Float64Array(N * N).fill(-1e9), R = N / 8; for (let j = 95; j < 162; j++) for (let i = 95; i < 162; i++) { const k = j * N + i; if (!A[k]) continue; const x = (i - 128) / R, y = (j - 128) / R, r2 = x * x + y * y; let w = 0; Z.forEach(([, f], q) => w += U.v['z' + q] * f(x, y, r2)); P[k] = w * Lab.TAU; S[k] = w; }
    Lab.image(a, S, N, N, { lo: -1, hi: 1, map: 'div', crop: [92, 92, 73, 73] }); const p = Lab.psf(A, P, N), s = Math.max(...p) / pk; Lab.image(b, p, N, N, { hi: Math.max(...p), f: t => Math.sqrt(t), crop: [92, 92, 73, 73] });
    const g = pen(c), pl = (m, col, w) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); m.forEach((v, i) => g.lineTo(20 + i * 7.4, 480 - v * 450)); g.stroke(); }; pl(m0, COL.mute, 2); pl(mtf(p), COL.red, 4); g.font = '500 20px Archivo'; g.fillStyle = COL.mute; g.fillText('perfect', 300, 200);
    const rms = Math.hypot(...Z.map((_, i) => U.v['z' + i])); U.read({ 'Total error': rms.toFixed(2) + ' waves rms', 'Strehl (peak ÷ perfect)': s.toFixed(2), 'exp(−σ²) predicts': Math.exp(-((Lab.TAU * rms) ** 2)).toFixed(2) }); };
};
}

{
const { W, pen, COL } = Lab, N = 128, SC = 512;
// Kolmogorov phase screen, r0 = 1 sample, periodic so the wind can blow for ever
let cache; const screen = () => cache ||= (() => { const n = SC, re = new Float64Array(n * n), im = new Float64Array(n * n), r = Lab.rng(4); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const fx = (i < n / 2 ? i : i - n) / n, fy = (j < n / 2 ? j : j - n) / n, f = Math.hypot(fx, fy); if (!f) continue; const a = Math.sqrt(.0229) * f ** (-11 / 6) / n; re[j * n + i] = a * Lab.gauss(r); im[j * n + i] = a * Lab.gauss(r); } Lab.fft2(re, im, n); return re; })();
function air(U, ao) {
  U.cols(3); const a = U.canvas(ao ? 'Wavefront after the mirror' : 'Wavefront arriving'), b = U.canvas('Star, this instant'), c = U.canvas('Star, long exposure');
  U.slider('r0', 'Air quality r₀ at 0.5 µm', 5, 40, 1, 15, x => x + ' cm'); U.slider('D', 'Aperture', .1, 10, .1, ao ? 8 : 4, x => x.toFixed(1) + ' m'); U.slider('l', 'Wavelength', .5, 5, .05, ao ? 2.2 : .5, x => x.toFixed(2) + ' µm'); U.slider('w', 'Wind', 0, 30, 1, 10, x => x + ' m/s');
  if (ao) { U.slider('n', 'Actuators across the mirror', 2, 40, 1, 16); U.slider('lag', 'Delay of the loop', 0, 10, .5, 2, x => x + ' ms'); U.choice('on', [[1, 'Loop closed'], [0, 'Loop open']], 1); }
  const PX = 60, S = screen(), at = (x, y) => { x = ((x % SC) + SC) % SC; y = ((y % SC) + SC) % SC; const i = x | 0, j = y | 0, u = x - i, v = y - j, I = (i + 1) % SC, J = (j + 1) % SC; return (S[j * SC + i] * (1 - u) + S[j * SC + I] * u) * (1 - v) + (S[J * SC + i] * (1 - u) + S[J * SC + I] * u) * v; };
  const A = new Float64Array(N * N), R = PX / 2; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) if (Math.hypot(i - 64, j - 64) <= R) A[j * N + i] = 1; const pk = Math.max(...Lab.psf(A, null, N));
  let L = new Float64Array(N * N), k = 0, t = 0, sr = 0, seed = 0; U.on = () => { L.fill(0); k = 0; sr = 0; }; const reset = () => U.on();
  const step = () => {
    const { r0, D, l, w, n, lag, on } = U.v, scale = Math.max(1, D / 10 * 1.6), m = D / PX, rs = r0 / 100 * (l / .5) ** 1.2;         // metres per pixel, r0 at this wavelength
    const g = m < .02 ? .02 : m, amp = (g / rs) ** (5 / 6), q = m / g; t += .012;                                                      // screen sample = g metres
    const ox = 40 + t * w / g, oy = 77 + t * w * .13 / g, P = new Float64Array(N * N), corr = ao && on; let mean = 0, cnt = 0;
    let F = null, C = 0; if (corr) { C = Math.max(2, n | 0); const d = lag / 1000 * w / g, sp = PX / (C - 1); F = new Float64Array(C * C); const av = Math.max(1, Math.round(sp * q / 2)); for (let j = 0; j < C; j++) for (let i = 0; i < C; i++) { let s = 0, z = 0; const st = Math.max(1, av / 2); for (let e = -av / 2; e <= av / 2; e += st) for (let h = -av / 2; h <= av / 2; h += st) { s += at(ox - d + (i * sp - R) * q + e, oy + (j * sp - R) * q + h); z++; } F[j * C + i] = s / z; } }
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const z = j * N + i; if (!A[z]) continue; const x = i - 64, y = j - 64; let p = at(ox + x * q, oy + y * q); if (corr) { const sp = PX / (C - 1), u = Math.min(C - 1.0001, Math.max(0, (x + R) / sp)), v = Math.min(C - 1.0001, Math.max(0, (y + R) / sp)), a0 = u | 0, b0 = v | 0, fu = u - a0, fv = v - b0; p -= (F[b0 * C + a0] * (1 - fu) + F[b0 * C + a0 + 1] * fu) * (1 - fv) + (F[(b0 + 1) * C + a0] * (1 - fu) + F[(b0 + 1) * C + a0 + 1] * fu) * fv; } P[z] = p * amp; mean += P[z]; cnt++; }
    mean /= cnt; const sh = new Float64Array(N * N).fill(-1e9); for (let z = 0; z < N * N; z++) if (A[z]) { P[z] -= mean; sh[z] = P[z]; }
    const I = Lab.psf(A, P, N); for (let z = 0; z < N * N; z++) L[z] += I[z]; k++; let v2 = 0; for (let z = 0; z < N * N; z++) v2 += P[z] ** 2; const top = corr ? 6 : Math.max(3, 2 * Math.sqrt(v2 / cnt)); Lab.image(a, sh, N, N, { lo: -top, hi: top, map: 'div', crop: [31, 31, 67, 67] }); Lab.image(b, I, N, N, { f: x => Math.sqrt(x), crop: [24, 24, 80, 80] }); Lab.image(c, L, N, N, { f: x => Math.sqrt(x), crop: [24, 24, 80, 80] });
    let mx = 0; for (const v of L) if (v > mx) mx = v; const ld = l * 1e-6 / D * 206265; U.read({ 'D ÷ r₀ at this wavelength': (D / rs).toFixed(1), 'Diffraction limit': (ld * 1000).toFixed(0) + ' mas', 'Seeing': (.98 * l * 1e-6 / rs * 206265).toFixed(2) + '″', 'Strehl of the long exposure': (mx / k / pk).toFixed(mx / k / pk < .01 ? 4 : 2), 'Frame': (80 / N * PX * ld).toFixed(2) + '″ across' });
  };
  let last = 0; const still = matchMedia('(prefers-reduced-motion: reduce)').matches; U.draw = step; U.button('Restart exposure', reset); if (still) U.button('Advance 40 steps', () => { for (let i = 0; i < 40; i++) step(); }); else U.loop(ts => { if (ts - last > 55) { last = ts; step(); } });
}
W.seeing = U => air(U, false); W.ao = U => air(U, true);
}

{
const { W, pen, COL } = Lab;
// Exposure calculator with a simulated postage stamp
W.etc = U => {
  const a = U.canvas('One simulated exposure of the star'), b = U.canvas('Where the noise comes from'), n = 48;
  U.slider('m', 'Star magnitude (V)', 10, 32, .1, 24, x => x.toFixed(1)); U.slider('t', 'Exposure', 0, 5, .05, 2, x => { const s = 10 ** x; return s < 120 ? s.toFixed(0) + ' s' : s < 7200 ? (s / 60).toFixed(0) + ' min' : (s / 3600).toFixed(1) + ' h'; }); U.slider('D', 'Aperture', .1, 39, .1, 8, x => x.toFixed(1) + ' m'); U.slider('w', 'Image width', .01, 3, .01, .7, x => x.toFixed(2) + '″'); U.slider('s', 'Sky brightness (mag/arcsec²)', 17, 23, .1, 21.8, x => x.toFixed(1)); U.slider('r', 'Read noise', 0, 15, .5, 3, x => x.toFixed(1) + ' e⁻');
  const pre = (m, D, w, s) => { U.set_m(m); U.set_D(D); U.set_w(w); U.set_s(s); U.update(); }; U.button('Backyard, city', () => pre(16, .2, 2.5, 18)); U.button('Backyard, dark', () => pre(18, .2, 2.5, 21.5)); U.button('8 m', () => pre(24, 8, .7, 21.8)); U.button('Hubble', () => pre(27, 2.4, .07, 22.8)); U.button('ELT with AO', () => pre(30, 39, .01, 21.8));
  U.draw = () => { const { m, D, w, s, r } = U.v, t = 10 ** U.v.t, rate = q => 3640e-26 * 10 ** (-.4 * q) * .16 / 6.626e-34 * Math.PI * D * D / 4 * .35, px = w / 4, S = rate(m) * t, sky = rate(s) * t * px * px, np = Math.PI * (.67 * 4) ** 2, Sa = .71 * S, B = sky * np, Rn = np * r * r, N = Math.sqrt(Sa + B + Rn), rg = Lab.rng(7), im = new Float64Array(n * n), sg = 4 / 2.355;
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const e = S * Math.exp(-((i - 23.5) ** 2 + (j - 23.5) ** 2) / 2 / sg / sg) / (Lab.TAU * sg * sg) + sky; im[j * n + i] = Lab.poisson(e, rg) + r * Lab.gauss(rg); }
    const sd = Math.sqrt(sky + r * r) + .3, top = S / (Lab.TAU * sg * sg); Lab.image(a, im, n, n, { lo: sky - 2 * sd, hi: sky + Math.max(5 * sd, top + 2 * sd) });
    const g = pen(b), V = [['star’s own photons', Sa, COL.blue], ['sky', B, COL.gold], ['read noise', Rn, COL.violet]], tot = Sa + B + Rn; g.font = '500 21px Archivo'; V.forEach(([k, v, c], i) => { const y = 90 + i * 130; g.fillStyle = COL.mute; g.fillText(k, 30, y - 14); g.fillStyle = '#e9e9ee'; g.textAlign = 'right'; g.fillText((100 * v / tot).toFixed(0) + '%', 482, y - 14); g.textAlign = 'left'; g.fillStyle = '#262833'; g.fillRect(30, y, 452, 24); g.fillStyle = c; g.fillRect(30, y, 452 * v / tot, 24); });
    const snr = Sa / N, sat = snr < 3 ? 'nothing certain' : snr < 5 ? 'a hint' : snr < 20 ? 'detected' : 'measured well'; U.read({ 'Signal-to-noise': snr < 100 ? snr.toFixed(1) : snr.toFixed(0), 'Verdict': sat, 'Photons from the star': S < 1e6 ? Math.round(S).toLocaleString() : S.toExponential(1), 'Sky per pixel': sky < 1e4 ? sky.toFixed(1) : sky.toExponential(1), 'Time for S/N = 5': (() => { const f = Sa / t, bg = (Sa + B) / t, T = (25 * bg + Math.sqrt((25 * bg) ** 2 + 4 * f * f * 25 * Rn)) / 2 / f / f; return T < 120 ? T.toPrecision(2) + ' s' : T < 7200 ? (T / 60).toFixed(0) + ' min' : T < 1e6 ? (T / 3600).toFixed(0) + ' h' : (T / 3.15e7).toPrecision(2) + ' years'; })() }); };
};
// Slit spectrograph
W.slit = U => {
  U.cols(1); const a = U.canvas('The spectrum on the detector', 1100, 90), b = U.canvas('Brightness against wavelength: a made-up star near the green magnesium lines', 1100, 320);
  U.slider('s', 'Slit width on the sky', .05, 3, .05, .8, x => x.toFixed(2) + '″'); U.slider('w', 'Star image width', .05, 2.5, .05, .8, x => x.toFixed(2) + '″'); U.slider('d', 'Beam on the grating', 20, 500, 10, 150, x => x + ' mm'); U.slider('D', 'Telescope aperture', .5, 39, .5, 8, x => x.toFixed(1) + ' m'); U.slider('b', 'Blaze angle', 10, 76, 1, 30, x => x + '°'); U.slider('v', 'Star’s velocity', -300, 300, 5, 0, x => x + ' km/s');
  const n = 4096, L0 = 515, dl = 5 / n, r = Lab.rng(12), lines = [[516.73, .85, .022], [517.27, .93, .022], [518.36, .95, .022]]; for (let i = 0; i < 90; i++) lines.push([513 + 9 * r(), .1 + .6 * r(), .006]);
  U.draw = () => { const { s, w, d, D, b: bl, v } = U.v, eff = Math.min(s, w * 1.1), R = 2 * Math.tan(bl * Math.PI / 180) * (d / 1000) / (D * eff / 206265), lim = 2 * (d / 1000) / Math.cos(bl * Math.PI / 180) * Math.sin(bl * Math.PI / 180) / 517.5e-9, Rr = 1 / Math.hypot(1 / R, 1 / lim), T = new Float64Array(n).fill(1);
    for (const [c, q, g] of lines) { const x = c * (1 + v / 299792); for (let i = Math.max(0, (x - L0 - 6 * g) / dl | 0); i < Math.min(n, (x - L0 + 6 * g) / dl); i++) T[i] *= 1 - q * Math.exp(-(((L0 + i * dl - x) / g) ** 2) / 2); }
    const sg = 517.5 / Rr / 2.355 / dl, h = Math.min(n, Math.ceil(4 * sg)), O = new Float64Array(n); if (sg < .4) O.set(T); else { const K = []; let ks = 0; for (let k = -h; k <= h; k += Math.max(1, h / 300 | 0)) { const g = Math.exp(-(k * k) / 2 / sg / sg); K.push([k, g]); ks += g; } for (let i = 0; i < n; i += 2) { let q = 0; for (const [k, g] of K) q += g * T[Math.max(0, Math.min(n - 1, i + k))]; O[i] = O[i + 1] = q / ks; } }
    const erf = x => { const t = 1 / (1 + .3275911 * x); return 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - .284496736) * t + .254829592) * t * Math.exp(-x * x); }, thru = erf(s / 2 / (w / 2.355) / Math.SQRT2);
    const g = pen(b); g.strokeStyle = COL.line; g.beginPath(); g.moveTo(0, 285); g.lineTo(1100, 285); g.stroke(); g.fillStyle = COL.mute; for (let k = 0; k <= 5; k++) g.fillText(L0 + k + ' nm', Math.min(1040, k * 220 + 4), 310); g.strokeStyle = COL.teal; g.lineWidth = 2; g.beginPath(); for (let i = 0; i < 1100; i++) g.lineTo(i, 285 - 255 * O[i / 1100 * n | 0]); g.stroke();
    const G = pen(a), im = G.createImageData(1100, 90); for (let i = 0; i < 1100; i++) { const q = O[i / 1100 * n | 0] * Math.sqrt(thru); for (let j = 0; j < 90; j++) { const e = q * Math.exp(-(((j - 45) / 20) ** 2) / 2), o = (j * 1100 + i) * 4; im.data[o] = 40 * e; im.data[o + 1] = 255 * e; im.data[o + 2] = 130 * e; im.data[o + 3] = 255; } } G.putImageData(im, 0, 0);
    U.read({ 'Resolving power R': Math.round(Rr).toLocaleString(), 'Velocity width': (299792 / Rr).toPrecision(2) + ' km/s', 'Light through the slit': (100 * thru).toFixed(0) + '%', 'Set by': R < lim ? (s < w * 1.1 ? 'the slit' : 'the star’s image') : 'the grating' }); };
};
}

{
const { W, pen, COL } = Lab, N = 128;
// Drag antennas, rotate the Earth, CLEAN the map
W.array = U => {
  const g0 = U.canvas('Antennas, seen from above: drag them', 512, 512, 'draw'), g1 = U.canvas('Fourier samples (u, v)'), g2 = U.canvas('Dirty image'), g3 = U.canvas('After CLEAN');
  U.slider('h', 'Hours of observing', 0, 12, .5, 4, x => x + ' h'); U.slider('dec', 'Declination of the source', -30, 90, 5, 45, x => x + '°'); U.slider('it', 'CLEAN steps', 0, 1500, 25, 300);
  let ants; const Yy = k => Array.from({ length: k }, (_, i) => { const a = (i % 3) * Lab.TAU / 3 + .1, r = .92 * (((i / 3 | 0) + 1) / Math.ceil(k / 3)) ** 1.5; return [r * Math.sin(a), r * Math.cos(a)]; });
  const set = a => { ants = a; U.update(); }; ants = Yy(9);
  U.button('Two dishes', () => set([[-.6, 0], [.6, .1]])); U.button('Y of 9', () => set(Yy(9))); U.button('Y of 27', () => set(Yy(27))); U.button('Random 12', () => set(Array.from({ length: 12 }, () => { const r = .92 * Math.sqrt(Math.random()), a = Lab.TAU * Math.random(); return [r * Math.cos(a), r * Math.sin(a)]; })));
  const sky = new Float64Array(N * N); const put = (x, y, s, f) => { for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) sky[j * N + i] += f * Math.exp(-((i - 64 - x) ** 2 + (j - 64 - y) ** 2) / 2 / s / s); };
  put(0, 0, .8, 1); put(27, 16, 3.2, .16); put(-27, -16, 3.8, .16); for (let k = 5; k < 25; k++) { put(k, .55 * k + 1.5 * Math.sin(k / 4), .8, .12); put(-k, -.55 * k - 1.5 * Math.sin(k / 4), .8, .07); }
  const Sr = Lab.shift(sky, N), Si = new Float64Array(N * N); Lab.fft2(Sr, Si, N);
  let drag = -1; const pos = e => { const r = g0.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2]; };
  g0.onpointerdown = e => { const p = pos(e); let b = .12; ants.forEach((a, i) => { const d = Math.hypot(a[0] - p[0], a[1] - p[1]); if (d < b) { b = d; drag = i; } }); if (drag >= 0) g0.setPointerCapture(e.pointerId); }; g0.onpointermove = e => { if (drag < 0) return; const p = pos(e); ants[drag] = p.map(v => Math.max(-.95, Math.min(.95, v))); U.set_it(0); U.update(); }; g0.onpointerup = g0.onpointercancel = () => drag = -1;
  U.draw = () => { const { h, dec, it } = U.v, lat = .6, d = dec * Math.PI / 180, K = N / 2 * .47, M = new Float64Array(N * N); let g = pen(g0); g.strokeStyle = COL.line; g.lineWidth = 1; ants.length < 13 && ants.forEach((a, i) => ants.slice(i + 1).forEach(b => { g.beginPath(); g.moveTo(256 + a[0] * 250, 256 - a[1] * 250); g.lineTo(256 + b[0] * 250, 256 - b[1] * 250); g.stroke(); })); g.fillStyle = COL.gold; ants.forEach(a => { g.beginPath(); g.arc(256 + a[0] * 250, 256 - a[1] * 250, 8, 0, 7); g.fill(); });
    g = pen(g1); g.fillStyle = COL.blue; const st = h ? Math.max(9, Math.round(h * 14)) : 1; ants.forEach((a, i) => ants.slice(i + 1).forEach(b => { const E = b[0] - a[0], No = b[1] - a[1], X = -Math.sin(lat) * No, Z = Math.cos(lat) * No; for (let k = 0; k < st; k++) { const H = st > 1 ? (k / (st - 1) - .5) * h * Math.PI / 12 : 0, u = Math.sin(H) * X + Math.cos(H) * E, v = -Math.sin(d) * Math.cos(H) * X + Math.sin(d) * Math.sin(H) * E + Math.cos(d) * Z; for (const s of [1, -1]) { g.fillRect(256 + s * u * 125 - 1.2, 256 - s * v * 125 - 1.2, 2.4, 2.4); const i0 = (Math.round(s * u * K) + 2 * N) % N, j0 = (Math.round(s * v * K) + 2 * N) % N; M[j0 * N + i0] = 1; } } }));
    let cnt = 0; for (const v of M) cnt += v; const re = Sr.map((v, i) => v * M[i]), im = Si.map((v, i) => v * M[i]), br = Float64Array.from(M), bi = new Float64Array(N * N); Lab.ifft2(re, im, N); Lab.ifft2(br, bi, N); const f = N * N / Math.max(cnt, 1), D = Lab.shift(re, N).map(v => v * f), B = Lab.shift(br, N).map(v => v * f), res = Float64Array.from(D), mod = new Float64Array(N * N);
    for (let q = 0; q < it; q++) { let b = 0, k = 0; for (let j = 24; j < 104; j++) for (let i = 24; i < 104; i++) { const v = res[j * N + i]; if (v > b) { b = v; k = j * N + i; } } if (b < .004) break; const F = .12 * b, y = k / N | 0, x = k % N; mod[k] += F; for (let j = 0; j < N; j++) { const jj = ((j - y + 64 + N) % N) * N; for (let i = 0; i < N; i++) res[j * N + i] -= F * B[jj + (i - x + 64 + N) % N]; } }
    const cb = new Float64Array(N * N); for (let j = 58; j < 71; j++) for (let i = 58; i < 71; i++) cb[j * N + i] = Math.exp(-((i - 64) ** 2 + (j - 64) ** 2) / 2 / 1.1); const fin = it ? Lab.convolve(mod, cb, N).map((v, i) => v + res[i]) : D, sq = t => Math.sqrt(t), top = Math.max(...D); Lab.image(g2, D, N, N, { lo: 0, hi: top * .6, f: sq, crop: [16, 16, 96, 96] }); Lab.image(g3, fin, N, N, { lo: 0, hi: Math.max(...fin) * .6, f: sq, crop: [16, 16, 96, 96] });
    let side = 0; for (let i = 0; i < N * N; i++) if (Math.hypot(i % N - 64, (i / N | 0) - 64) > 5) side = Math.max(side, Math.abs(B[i])); U.read({ 'Antennas': ants.length, 'Baselines': ants.length * (ants.length - 1) / 2, 'Fourier plane filled': (100 * cnt / (Math.PI * (K * 1.9) ** 2)).toFixed(0) + '%', 'Worst sidelobe': (100 * side).toFixed(0) + '%' }); };
};
// Lyot coronagraph
W.corona = U => {
  const n = 256, R = 16; U.cols(3); const a = U.canvas('No coronagraph'), b = U.canvas('Light at the second pupil'), c = U.canvas('After mask and stop');
  U.slider('m', 'Mask half-width', 0, 8, .1, 3, x => x.toFixed(1) + ' λ/D'); U.slider('s', 'Lyot stop radius', .3, 1.1, .02, .74, x => Math.round(x * 100) + '% of pupil'); U.slider('q', 'Planet contrast', 3, 10, .1, 6, x => '10^−' + x.toFixed(1)); U.slider('r', 'Planet angle', 1, 14, .1, 7, x => x.toFixed(1) + ' λ/D'); U.slider('e', 'Mirror error (at 600 nm)', -2, 2, .1, 0, x => (10 ** x).toPrecision(2) + ' nm rms');
  const rg = Lab.rng(3), er = new Float64Array(n * n).map(() => Lab.gauss(rg)), ei = new Float64Array(n * n); Lab.fft2(er, ei, n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const k = Math.hypot(i < 128 ? i : i - n, j < 128 ? j : j - n) * 2 * R / n, w = k > .7 && k < 20 ? (k + .4) ** -1.3 : 0; er[j * n + i] *= w; ei[j * n + i] *= w; } Lab.ifft2(er, ei, n);
  const soft = (e, i, j) => Math.max(0, Math.min(1, (e - Math.hypot(i - 128, j - 128) / R) * R + .5)); let s2 = 0, s0 = 0; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) if (Math.hypot(i - 128, j - 128) <= R) { s2 += er[j * n + i] ** 2; s0++; } const rms = Math.sqrt(s2 / s0);
  const run = (tilt, mask, stop, nm, amp) => { const re = new Float64Array(n * n), im = new Float64Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const A = soft(1, i, j); if (!A) continue; const p = Lab.TAU * nm / 600 * er[j * n + i] / rms + Math.PI * tilt * (i - 128) / R, k = ((j + 128) % n) * n + (i + 128) % n; re[k] = A * Math.cos(p) * amp; im[k] = A * Math.sin(p) * amp; }
    Lab.fft2(re, im, n); if (mask) for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const q = Math.hypot(i < 128 ? i : i - n, j < 128 ? j : j - n) * 2 * R / n, t = 1 - Math.exp(-((q / mask) ** 2) * .6931); re[j * n + i] *= t; im[j * n + i] *= t; } let ly = null; if (stop) { Lab.ifft2(re, im, n); ly = Lab.shift(re.map((v, i) => v * v + im[i] * im[i]), n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const k = ((j + 128) % n) * n + (i + 128) % n, A = soft(stop, i, j); re[k] *= A; im[k] *= A; } Lab.fft2(re, im, n); } return [Lab.shift(re.map((v, i) => v * v + im[i] * im[i]), n), ly]; };
  U.draw = () => { const { m, s, q, r, e } = U.v, nm = 10 ** e, amp = 10 ** (-q / 2), p0 = run(0, 0, 0, nm, 1)[0], pp = run(r, 0, 0, nm, amp)[0], ref = Math.max(...run(0, 0, s, 0, 1)[0]), [st, ly] = run(0, m, s, nm, 1), pl = run(r, m, s, nm, amp)[0], top = Math.max(...p0), tot = p0.map((v, i) => (v + pp[i]) / top), out = st.map((v, i) => (v + pl[i]) / ref), cr = [128 - 60, 128 - 60, 121, 121];
    Lab.image(a, tot, n, n, { hi: 1, f: Lab.logf(q + 1.5), crop: cr }); Lab.image(b, ly, n, n, { f: t => Math.sqrt(t), crop: [106, 106, 45, 45] }); Lab.image(c, out, n, n, { hi: 1, f: Lab.logf(q + 1.5), crop: cr }); const g = b.getContext('2d'); g.strokeStyle = COL.teal; g.lineWidth = 3; g.beginPath(); g.arc(256 * 45.0 / 45 , 256, s * R / 45 * 512, 0, 7); g.stroke();
    let z = 0, k = 0; const px = 2 * R / n; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const d = Math.hypot(i - 128, j - 128) * px; if (Math.abs(d - r) < 1) { z += st[j * n + i] / ref; k++; } } z /= k; const P = Math.max(...pl) / ref; U.read({ 'Starlight left at the planet’s radius': z.toExponential(1), 'Planet peak': P.toExponential(1), 'Planet ÷ leftover': (P / z).toPrecision(2), 'Same brightness scale': 'left and right' }); };
};
}
