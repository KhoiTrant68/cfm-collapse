/* The exact flow on a triangle of three training points, solved in the browser.
 *
 * Same fields as scripts/theory/theory_basin_map.py: atoms a_0, a_1, a_2 on the unit circle, one condition per atom
 * whose prior favours it by a factor e^B (B = 2), and a uniform unconditional prior. A field is a fixed combination
 * sum_k c_k v_k of exact fields with sum_k c_k = 1. Write s = t/(1-t) and y = x/(1-t). The flow is then
 *
 *     dy/ds = M(s y),    M(xi) = sum_k c_k (posterior mean of the atoms under prior k, weights p_k(j) e^{<xi, a_j>}),
 *
 * and M settles on the endpoint. Steps are bounded in s^2/2, the time in which the equation is not stiff.
 */
(function (root) {
  "use strict";
  const H = Math.sqrt(3) / 2, G = Math.exp(2);
  const ATOMS = [[0, 1], [-H, -0.5], [H, -0.5]];
  // Endpoints by class: the atoms, the centre, then the midpoint of the edge opposite each atom.
  const ENDS = ATOMS.concat([[0, 0], [0, -0.5], [H / 2, 0.25], [-H / 2, 0.25]]);
  const M1 = (G - 1) / (G + 2), W_CENTRE = 1 / (M1 * M1) - 1;                 // the centre attracts above this w
  const W_EDGE = 1.5 / Math.tanh(1) ** 2 - 1;                                 // an edge midpoint attracts above this w

  /** Coefficients of the three conditional fields and of the unconditional one. */
  function field(kind, w) {
    if (kind === "one") return { kind, c: [1, 0, 0, 0], blends: [false, false] };
    if (kind === "guidance") return { kind, c: [1 + w, 0, 0, -w], blends: [false, false] };
    if (kind === "negative") return { kind, c: [1 + w, -w, 0, 0], blends: [false, false] };
    if (kind === "conjunction") {
      const a = (1 + w) / 3;
      return { kind, c: [a, a, a, -w], blends: [w > W_CENTRE, w > W_EDGE] };
    }
    throw new Error("unknown field " + kind);
  }

  const m = [0, 0];
  /** M(xi), written into m. The combination puts the weight e_j (r + (G-1) r_j) on atom j. */
  function mean(c, a, b) {
    const l0 = b, l1 = -H * a - 0.5 * b, l2 = H * a - 0.5 * b, top = Math.max(l0, l1, l2);
    const e0 = Math.exp(l0 - top), e1 = Math.exp(l1 - top), e2 = Math.exp(l2 - top), sum = e0 + e1 + e2, g = G - 1;
    const r0 = c[0] / (sum + g * e0), r1 = c[1] / (sum + g * e1), r2 = c[2] / (sum + g * e2);
    const r = r0 + r1 + r2 + c[3] / sum;
    const w0 = e0 * (r + g * r0), w1 = e1 * (r + g * r1), w2 = e2 * (r + g * r2);
    m[0] = H * (w2 - w1);
    m[1] = w0 - 0.5 * (w1 + w2);
  }

  /** One Runge-Kutta step of dy/ds = M(s y) from s to s + h, on p = [x, y]. */
  function step(c, p, s, h) {
    const x = p[0], y = p[1], mid = s + h / 2, end = s + h;
    mean(c, s * x, s * y);
    const ax = m[0], ay = m[1];
    mean(c, mid * (x + h / 2 * ax), mid * (y + h / 2 * ay));
    const bx = m[0], by = m[1];
    mean(c, mid * (x + h / 2 * bx), mid * (y + h / 2 * by));
    const cx = m[0], cy = m[1];
    mean(c, end * (x + h * cx), end * (y + h * cy));
    p[0] = x + h / 6 * (ax + 2 * bx + 2 * cx + m[0]);
    p[1] = y + h / 6 * (ay + 2 * by + 2 * cy + m[1]);
  }

  /** Largest step in s^2/2: Runge-Kutta stays stable while (step) x (sum of |c_k|) is below about 2.8. */
  function limit(c) {
    return Math.min(0.5, 1.6 / (Math.abs(c[0]) + Math.abs(c[1]) + Math.abs(c[2]) + Math.abs(c[3])));
  }

  /** Class (index into ENDS) of the endpoint of the flow that starts at (x, y). */
  function endpoint(f, x, y) {
    const c = f.c, du = limit(c), p = [x, y];
    let s = 0, near = 0, second = 0;
    for (;;) {
      const h = Math.min(0.08, du / Math.max(s, 1e-9));
      step(c, p, s, h);
      s += h;
      const a = s * p[0], b = s * p[1], l = [b, -H * a - 0.5 * b, H * a - 0.5 * b];
      near = l[0] >= l[1] ? (l[0] >= l[2] ? 0 : 2) : (l[1] >= l[2] ? 1 : 2);
      const u = (near + 1) % 3, v = (near + 2) % 3, far = l[u] >= l[v] ? v : u;
      second = 3 - near - far;
      const gap = l[near] - l[second], rest = l[second] - l[far];
      if (gap > 16) return near;                                              // every posterior sits on one atom
      if (f.blends[0] && s > 3 && gap + rest < 0.05) return 3;                // settled at the centre
      if (f.blends[1] && gap < 0.05 && rest > 16) return 4 + far;             // settled at the midpoint of an edge
      if (s > 40) {
        if (f.blends[0] && gap + rest < 5) return 3;
        if (f.blends[1] && gap < 5 && rest > 16) return 4 + far;
        return near;
      }
    }
  }

  /** Positions at the increasing times ts, all below 1, of the flow that starts at (x, y): [x, y, x, y, ...]. */
  function path(f, x, y, ts) {
    const c = f.c, du = limit(c), p = [x, y], out = new Float32Array(2 * ts.length);
    let s = 0;
    ts.forEach((t, k) => {
      const goal = t / (1 - t);
      while (s < goal - 1e-12) {
        const h = Math.min(0.08, du / Math.max(s, 1e-9), goal - s);
        step(c, p, s, h);
        s += h;
      }
      out[2 * k] = p[0] * (1 - t);
      out[2 * k + 1] = p[1] * (1 - t);
    });
    return out;
  }

  root.ExactFlow = { ATOMS, ENDS, W_CENTRE, W_EDGE, field, endpoint, path };
})(typeof window === "undefined" ? globalThis : window);
