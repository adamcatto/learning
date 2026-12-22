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
