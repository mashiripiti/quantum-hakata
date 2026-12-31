// Four dimensions by hand: rotation of a point in the plane of two axes, and the view from a point on the fourth axis.
export const turn4 = (m, a, b, t) => { const c = Math.cos(t), s = Math.sin(t); for (let j = 0; j < 4; j++) { const p = m[a][j], q = m[b][j]; m[a][j] = c * p - s * q; m[b][j] = s * p + c * q; } return m; };      // m: four rows; a rotation from the left, about the fixed axes of the room
export const unit4 = () => [0, 1, 2, 3].map(i => [0, 1, 2, 3].map(j => +(i === j)));
export const apply4 = (m, v) => m.map(r => r[0] * v[0] + r[1] * v[1] + r[2] * v[2] + r[3] * v[3]);
/* rounding errors of many small turns are taken out again (Gram and Schmidt) */
export const tidy4 = m => { for (let i = 0; i < 4; i++) { for (let k = 0; k < i; k++) { const d = m[i].reduce((s, x, j) => s + x * m[k][j], 0); for (let j = 0; j < 4; j++) m[i][j] -= d * m[k][j]; } const l = Math.hypot(...m[i]); for (let j = 0; j < 4; j++) m[i][j] /= l; } return m; };
/* an eye at the distance d on the fourth axis: what lies nearer to it is seen larger */
export const seen4 = (v, d) => { const f = d / (d - v[3]); return [v[0] * f, v[1] * f, v[2] * f, f]; };
