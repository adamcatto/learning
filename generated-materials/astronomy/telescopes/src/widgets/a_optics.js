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
