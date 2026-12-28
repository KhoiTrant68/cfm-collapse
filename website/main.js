/* The project page: the picture at the top, the training slider, the exact-flow explorer, the photo pairs and the
 * charts of the held-out test. The flow itself is solved in flow.js; every other number comes from data.js. */
(function () {
  "use strict";
  const $ = (q, el) => (el || document).querySelector(q);
  const DATA = window.PAGE_DATA, E = window.ExactFlow;
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  // Colour of each endpoint: the three training points, then the blends.
  const HEX = ["#4d9cc9", "#66b566", "#7262da", "#d55e00", "#d55e00", "#d55e00", "#d55e00"];
  const TIMES = Array.from({ length: 49 }, (_, k) => k / 50);                 // the last piece, to t = 1, is straight

  function add(parent, tag, cls, text) {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (text !== undefined) el.textContent = text;
    return parent.appendChild(el);
  }
  /** Run once, the first time el is well inside the window. */
  function whenSeen(el, run) {
    if (calm || !("IntersectionObserver" in window)) return;
    const eye = new IntersectionObserver((seen) => {
      if (seen.some((s) => s.isIntersecting)) { eye.disconnect(); run(); }
    }, { threshold: 0.6 });
    eye.observe(el);
  }
  /** The same n Gaussian starting points every time. */
  function starts(n) {
    let seed = 20261228;
    const next = () => ((seed = (seed * 48271) % 2147483647) / 2147483647);
    return Array.from({ length: n }, () => {
      const r = Math.sqrt(-2 * Math.log(next())), a = 2 * Math.PI * next();
      return [r * Math.cos(a), r * Math.sin(a)];
    });
  }
  const run = (f, x, y) => ({ path: E.path(f, x, y, TIMES), end: E.endpoint(f, x, y) });
  /** The k-th stored point of a run; the one after the last is its endpoint. */
  const spot = (r, k) => (k < TIMES.length ? [r.path[2 * k], r.path[2 * k + 1]] : E.ENDS[r.end]);

  /** A training point (triangle) or a blend (diamond), centred at pixel (x, y). */
  function marker(ctx, x, y, r, blend) {
    ctx.beginPath();
    if (blend) { ctx.moveTo(x, y - r); ctx.lineTo(x + r, y); ctx.lineTo(x, y + r); ctx.lineTo(x - r, y); }
    else { ctx.moveTo(x, y - 1.25 * r); ctx.lineTo(x + 1.2 * r, y + 0.85 * r); ctx.lineTo(x - 1.2 * r, y + 0.85 * r); }
    ctx.closePath();
    ctx.fillStyle = blend ? HEX[3] : "#111";
    ctx.strokeStyle = "#fff";
    ctx.lineWidth = r / 3.6;
    ctx.stroke();
    ctx.fill();
  }

  // ------------------------------------------------------------------------------------------ the picture at the top
  (function art() {
    const canvas = $("#art"), ctx = canvas.getContext("2d"), L = 2.6, last = TIMES.length;
    const f = E.field("conjunction", 2.32), runs = starts(700).filter(([x, y]) => Math.hypot(x, y) < L).map(([x, y]) => run(f, x, y));
    let size = 0, drawn = 0;
    const X = (x) => ((x + L) / (2 * L)) * size, Y = (y) => ((L - y) / (2 * L)) * size;
    function grow(to) {
      ctx.lineWidth = 0.0021 * size;
      ctx.globalAlpha = 0.6;
      runs.forEach((r) => {
        ctx.strokeStyle = HEX[r.end];
        ctx.beginPath();
        for (let k = drawn; k <= to; k++) { const p = spot(r, k); ctx[k > drawn ? "lineTo" : "moveTo"](X(p[0]), Y(p[1])); }
        ctx.stroke();
      });
      ctx.globalAlpha = 1;
      drawn = to;
      if (to === last) E.ENDS.forEach((z, k) => marker(ctx, X(z[0]), Y(z[1]), 0.017 * size, k > 2));
    }
    function fit() {
      const want = Math.round(canvas.clientWidth * devicePixelRatio), to = drawn;
      if (!want || want === size) return;
      size = canvas.width = canvas.height = want;
      drawn = 0;
      if (to) grow(to);
    }
    new ResizeObserver(fit).observe(canvas);
    fit();
    if (calm) grow(last);
    else {
      let t0 = 0;
      requestAnimationFrame(function frame(now) {
        t0 = t0 || now;
        const to = Math.min(last, Math.floor((now - t0) / 60));
        if (to > drawn) grow(to);
        if (drawn < last) requestAnimationFrame(frame);
      });
    }
  })();

  // ------------------------------------------------------------------------------------- photos cut from one picture
  function tile(parent, picture, cols, rows, c, r, cls) {
    const el = add(parent, "div", "tile " + (cls || ""));
    el.style.backgroundImage = "url(assets/" + picture + ")";
    el.style.backgroundSize = 100 * cols + "% " + 100 * rows + "%";
    el.style.backgroundPosition = (100 * c) / (cols - 1) + "% " + (100 * r) / (rows - 1) + "%";
    return el;
  }

  (function training() {
    const box = $("#photos"), slider = $("#train"), button = $("#train-play"), steps = DATA.training, rows = 3;
    add(box, "div", "head", "given");
    add(box, "div", "head six", "six completions");
    add(box, "div", "head", "training photo");
    const tiles = [];
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < 8; c++) tiles.push([tile(box, "training.png", 8, rows * steps.length, c, r, c === 7 ? "train" : ""), r]);
    }
    function show() {
      const k = +slider.value, now = steps[k];
      tiles.forEach(([el, r]) => { el.style.backgroundPositionY = (100 * (k * rows + r)) / (rows * steps.length - 1) + "%"; });
      $("#train-iter").textContent = now.iter.toLocaleString("en-US");
      $("#train-spread").textContent = now.spread >= 100 ? now.spread.toFixed(0) : now.spread.toFixed(2);
      slider.setAttribute("aria-valuetext", now.iter + " iterations");
    }
    let timer = 0;
    const stop = () => { clearInterval(timer); timer = 0; button.textContent = "Play training"; };
    function start() {
      stop();
      slider.value = 0;
      show();
      button.textContent = "Stop";
      timer = setInterval(() => {
        slider.value = +slider.value + 1;
        show();
        if (+slider.value === steps.length - 1) stop();
      }, 900);
    }
    slider.addEventListener("input", () => { stop(); show(); });
    button.addEventListener("click", () => (timer ? stop() : start()));
    show();
    whenSeen(box, start);
  })();

  (function pairs() {
    const box = $("#pairs");
    for (let r = 0; r < 3; r++) for (let c = 0; c < 8; c++) tile(box, "blends.png", 8, 3, c, r, r === 1 ? "mix" : "");
    DATA.blends.forEach((p) => add(box, "div", "head", Math.round(100 * p) + "%"));
  })();

  // --------------------------------------------------------------------------------------------------- the exact flow
  (function explorer() {
    const L = 3, MIRROR = [0, 2, 1, 3, 4, 6, 5], RGB = HEX.map((h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)));
    const canvas = $("#map"), ctx = canvas.getContext("2d"), layer = document.createElement("canvas");
    const slider = $("#w"), playButton = $("#play"), says = $("#map-says"), STARTS = starts(320);
    let field = null, size = 0, job = 0, share = [], start = null, pinned = false, film = null;

    const X = (x) => ((x + L) / (2 * L)) * size, Y = (y) => ((L - y) / (2 * L)) * size;
    const percent = (p) => (p < 0.005 ? "Under 1%" : p > 0.995 ? "Over 99%" : Math.round(100 * p) + "%");

    /** Do row(0), ..., row(count - 1) in slices that leave the page responsive. A newer job ends this one for good. */
    const sliced = (id, count, row) => new Promise((done) => {
      let i = 0;
      (function slice() {
        if (id !== job) return;
        const t0 = performance.now();
        while (i < count && performance.now() - t0 < 14) row(i++);
        if (i < count) requestAnimationFrame(slice);
        else done();
      })();
    });

    /** The class shared by cell (i, j) of a grid and its neighbours, or -1 where they differ. */
    function common(g, i, j) {
      const c = g.cls[i * g.n + j];
      for (let a = Math.max(0, i - 1); a <= Math.min(g.n - 1, i + 1); a++) {
        for (let b = Math.max(0, j - 1); b <= Math.min(g.n - 1, j + 1); b++) if (g.cls[a * g.n + b] !== c) return -1;
      }
      return c;
    }
    /** Endpoint classes on n x n starting points, n even. Given the grid with n/2, only cells near a border are solved. */
    async function grid(id, n, half) {
      const f = field, cls = new Uint8Array(n * n), mirrored = f.kind !== "negative", cols = mirrored ? n / 2 : n;
      await sliced(id, n, (i) => {
        const y = L - ((i + 0.5) * 2 * L) / n;
        for (let j = 0; j < cols; j++) {
          let c = half ? common(half, i >> 1, j >> 1) : -1;
          if (c < 0) c = E.endpoint(f, -L + ((j + 0.5) * 2 * L) / n, y);
          cls[i * n + j] = c;
          if (mirrored) cls[i * n + n - 1 - j] = MIRROR[c];
        }
      });
      return { n, cls };
    }
    /** Colour the regions, with white borders and stripes where the flow ends on the midpoint of an edge. */
    function paint({ n, cls }) {
      layer.width = layer.height = n;
      const g = layer.getContext("2d"), img = g.createImageData(n, n), line = Math.round(n / 300), period = Math.round(n / 34);
      for (let i = 0; i < n; i++) {
        for (let j = 0; j < n; j++) {
          const at = i * n + j, c = cls[at], down = Math.min(n - 1, i + line), right = Math.min(n - 1, j + line);
          const pale = cls[down * n + j] !== c || cls[i * n + right] !== c ? 0.92 : c > 3 && (i + j) % period < 0.3 * period ? 0.5 : 0;
          for (let k = 0; k < 3; k++) img.data[4 * at + k] = RGB[c][k] + pale * (255 - RGB[c][k]);
          img.data[4 * at + 3] = 255;
        }
      }
      g.putImageData(img, 0, 0);
      draw();
    }

    /** n equally likely values of a standard normal, so that every pair of them stands for the same share of the starts. */
    const Q = (function quantiles(n) {
      const out = [], h = 1e-3;
      for (let x = -6, mass = 0; out.length < n; x += h) {
        mass += (h * Math.exp(-((x + h / 2) ** 2) / 2)) / Math.sqrt(2 * Math.PI);
        if (mass >= (out.length + 0.5) / n) out.push(x + h);
      }
      return out;
    })(84);
    async function measure(id) {
      const f = field, n = Q.length, count = [0, 0, 0, 0, 0, 0, 0];
      await sliced(id, n, (i) => { for (let j = 0; j < n; j++) count[E.endpoint(f, Q[j], Q[i])]++; });
      return count.map((c) => c / (n * n));
    }
    function report() {
      const edges = share[4] + share[5] + share[6], blend = share[3] + edges, big = $("#share"), bar = $("#bar");
      big.textContent = blend > 0 ? percent(blend) + " end on a blend" : "All end on a training point";
      big.classList.toggle("hot", blend > 0);
      bar.textContent = "";
      [share[0], share[1], share[2], share[3], edges].forEach((p, k) => {
        if (p <= 0) return;
        const s = add(bar, "span", k === 4 ? "stripes" : "");
        s.style.flex = p + " 1 0";
        s.style.backgroundColor = HEX[k];
      });
    }

    async function update() {
      const kind = $("#kinds input:checked").value, w = +slider.value, id = ++job;
      field = E.field(kind, w);
      $("#w-out").textContent = w.toFixed(2);
      $("#strength").classList.toggle("off", kind === "one");
      slider.disabled = kind === "one";
      $(".marks").style.visibility = kind === "conjunction" ? "visible" : "hidden";
      stop();
      const rough = await grid(id, 152, await grid(id, 76)), good = await grid(id, 304, rough);
      follow();
      paint(good);
      share = await measure(id);
      report();
      paint(await grid(id, 608, good));
    }

    function dot(x, y, r, color) {
      ctx.beginPath();
      ctx.arc(x, y, r, 0, 2 * Math.PI);
      ctx.fillStyle = color;
      ctx.fill();
    }
    /** Pixel position of a run at time t. */
    function along(r, t) {
      const n = TIMES.length, k = Math.min(n - 1, Math.floor(t / TIMES[1])), next = k === n - 1 ? 1 : TIMES[k + 1];
      const s = (t - TIMES[k]) / (next - TIMES[k]), a = spot(r, k), b = spot(r, k + 1);
      return [X(a[0] + s * (b[0] - a[0])), Y(a[1] + s * (b[1] - a[1]))];
    }

    function draw() {
      if (!size || !field) return;
      const dim = film ? film.dim : 1;
      ctx.clearRect(0, 0, size, size);
      ctx.globalAlpha = dim;
      ctx.imageSmoothingQuality = "high";
      ctx.drawImage(layer, 0, 0, size, size);
      ctx.strokeStyle = dim < 0.6 ? getComputedStyle(document.body).color : "#1a1a1a";
      ctx.lineWidth = 0.0022 * size;
      ctx.globalAlpha = 0.5;
      ctx.setLineDash([0.012 * size, 0.009 * size]);
      [1, 2].forEach((r) => { ctx.beginPath(); ctx.arc(X(0), Y(0), (r * size) / (2 * L), 0, 2 * Math.PI); ctx.stroke(); });
      ctx.setLineDash([]);
      ctx.beginPath();
      E.ATOMS.forEach((a, k) => ctx[k ? "lineTo" : "moveTo"](X(a[0]), Y(a[1])));
      ctx.closePath();
      ctx.stroke();
      ctx.globalAlpha = 1;
      if (film) {
        film.runs.forEach((r) => {
          const now = along(r, film.t), before = along(r, Math.max(0, film.t - 0.06));
          ctx.strokeStyle = HEX[r.end];
          ctx.globalAlpha = 0.45 * film.dots;
          ctx.lineWidth = 0.0032 * size;
          ctx.beginPath(); ctx.moveTo(before[0], before[1]); ctx.lineTo(now[0], now[1]); ctx.stroke();
          ctx.globalAlpha = film.dots;
          dot(now[0], now[1], 0.0052 * size, HEX[r.end]);
        });
        ctx.globalAlpha = 1;
        // Discs whose areas are the shares of the starts.
        share.forEach((p, k) => dot(X(E.ENDS[k][0]), Y(E.ENDS[k][1]), 0.105 * size * Math.sqrt(p * film.discs), HEX[k]));
      }
      if (start) {
        ctx.lineJoin = ctx.lineCap = "round";
        [["#fff", 0.0105], ["#111", 0.0048]].forEach(([color, w]) => {
          ctx.strokeStyle = color;
          ctx.lineWidth = w * size;
          ctx.beginPath();
          for (let k = 0; k <= TIMES.length; k++) { const p = spot(start, k); ctx[k ? "lineTo" : "moveTo"](X(p[0]), Y(p[1])); }
          ctx.stroke();
        });
        const p = spot(start, 0);
        dot(X(p[0]), Y(p[1]), 0.0125 * size, "#fff");
        dot(X(p[0]), Y(p[1]), 0.0092 * size, HEX[start.end]);
      }
      E.ENDS.forEach((z, k) => { if (k < 3 || field.blends[k > 3 ? 1 : 0]) marker(ctx, X(z[0]), Y(z[1]), 0.0135 * size, k > 2); });
    }

    /** Solve again from the chosen start, say where it ends, and draw. */
    function follow() {
      if (start) start = run(field, start.path[0], start.path[1]);
      says.textContent = !start ? "Point at the map to follow one starting point."
        : start.end < 3 ? "This start ends on a training point."
        : start.end === 3 ? "This start ends on a blend: the average of all three training points."
        : "This start ends on a blend: halfway between two training points.";
      draw();
    }
    function moveTo(x, y) {
      start = { path: [Math.max(-L, Math.min(L, x)), Math.max(-L, Math.min(L, y))] };
      follow();
    }
    function point(ev) {
      const r = canvas.getBoundingClientRect();
      moveTo(((ev.clientX - r.left) / r.width) * 2 * L - L, L - ((ev.clientY - r.top) / r.height) * 2 * L);
    }

    function stop() { film = null; playButton.textContent = "Play the flow"; }
    function play() {
      if (film) { stop(); draw(); return; }
      start = null;
      follow();
      const runs = STARTS.map(([x, y]) => run(field, x, y)).sort((a, b) => (a.end > 2) - (b.end > 2));     // blends on top
      const mine = (film = { runs, t: 0, dim: 1, dots: 1, discs: 0 });
      const ramp = (ms, a, b) => Math.max(0, Math.min(1, (ms - a) / (b - a)));
      playButton.textContent = "Stop";
      let t0 = 0;
      requestAnimationFrame(function frame(now) {
        if (film !== mine) return;
        t0 = t0 || now;
        const ms = now - t0;
        mine.dim = 1 - 0.86 * (ramp(ms, 0, 500) - ramp(ms, 7200, 7800));
        mine.t = ramp(ms, 900, 5400);
        mine.dots = 1 - ramp(ms, 5400, 5700);
        mine.discs = ramp(ms, 5400, 5800) - ramp(ms, 7200, 7800);
        if (ms > 7800) stop();
        draw();
        if (film) requestAnimationFrame(frame);
      });
    }

    function fit() {
      const want = Math.round(Math.min(1200, canvas.clientWidth * devicePixelRatio));
      if (!want || want === size) return;
      size = canvas.width = canvas.height = want;
      draw();
    }
    // A slider's thumb, 16 px wide, stops half its width short of either end.
    [["#mark-centre", E.W_CENTRE], ["#mark-edge", E.W_EDGE]].forEach(([q, w]) => {
      $(q).style.left = "calc(8px + " + w / slider.max + " * (100% - 16px))";
    });
    $("#kinds").addEventListener("change", update);
    slider.addEventListener("input", update);
    playButton.addEventListener("click", play);
    canvas.addEventListener("pointerdown", (ev) => { stop(); pinned = true; point(ev); });
    canvas.addEventListener("pointermove", (ev) => { if (!film && (ev.pointerType === "mouse" || ev.buttons)) { pinned = false; point(ev); } });
    canvas.addEventListener("pointerleave", () => { if (!pinned && start) { start = null; follow(); } });
    canvas.addEventListener("keydown", (ev) => {
      const go = { ArrowLeft: [-0.1, 0], ArrowRight: [0.1, 0], ArrowUp: [0, 0.1], ArrowDown: [0, -0.1] }[ev.key];
      if (!go) return;
      ev.preventDefault();
      stop();
      pinned = true;
      const p = start ? start.path : [0, 0];
      moveTo(p[0] + go[0], p[1] + go[1]);
    });
    new ResizeObserver(fit).observe(canvas);
    fit();
    update();
    whenSeen(canvas, () => { if (!start && !film) play(); });
  })();

  // ------------------------------------------------------------------------------------------------ the held-out test
  (function test() {
    const box = $("#charts"), W = 300, H = 190, left = 38, right = 8, top = 10, bottom = 26;
    const x = (s) => left + ((Math.log(5) - Math.log(s)) / Math.log(5 / 0.02)) * (W - left - right);
    const y = (p) => top + (1 - p) * (H - top - bottom);
    const points = (s, v) => s.map((q, k) => x(q).toFixed(1) + " " + y(v[k]).toFixed(1));
    const signed = (p) => (p >= 0 ? "+" : "\u2212") + Math.abs(100 * p).toFixed(1);
    const row = (m, k) => "seen " + (100 * m.seen[k]).toFixed(1) + "%, unseen " + (100 * m.unseen[k]).toFixed(1) + "%, gap "
      + signed(m.diff[k]) + " [" + signed(m.lo[k]) + ", " + signed(m.hi[k]) + "]";
    const key = (line, dot, text) => '<span><svg viewBox="0 0 34 12"><path class="' + line + '" d="M0 6H34"/><circle class="' + dot
      + '" cx="17" cy="6" r="4"/></svg>' + text + "</span>";
    add(box, "div", "legend chart").innerHTML = key("seen", "a", "seen: its training images") + key("unseen", "b", "unseen: as many other images");

    const charts = DATA.test.map((m, nr) => {
      const div = add(box, "div", "chart"), s = m.s, gap = Math.max(...m.diff.map(Math.abs));
      add(div, "h3", "", m.title);
      const note = add(div, "p"), rest = "Largest gap: " + Math.round(100 * gap) + " points";
      note.textContent = rest;
      let svg = '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + m.title
        + ': share of samples that end on a seen and on an unseen image, by takeover level">';
      [0, 0.5, 1].forEach((p) => {
        svg += '<path class="grid" d="M' + left + " " + y(p) + "H" + (W - right) + '"/><text x="' + (left - 7) + '" y="' + (y(p) + 4)
          + '" text-anchor="end">' + 100 * p + "%</text>";
      });
      [5, 1, 0.2, 0.05].forEach((q) => { svg += '<text x="' + x(q) + '" y="' + (H - 8) + '" text-anchor="middle">' + q + "</text>"; });
      svg += '<path class="area" d="M' + points(s, m.seen).concat(points(s, m.unseen).reverse()).join("L") + 'Z"/>'
        + '<path class="cross" d="M0 ' + top + "V" + (H - bottom) + '"/>'
        + '<path class="unseen" d="M' + points(s, m.unseen).join("L") + '"/><path class="seen" d="M' + points(s, m.seen).join("L") + '"/>';
      s.forEach((q, k) => { svg += '<circle class="b" cx="' + x(q) + '" cy="' + y(m.unseen[k]) + '" r="3.6"/>'; });
      s.forEach((q, k) => { svg += '<circle class="a" cx="' + x(q) + '" cy="' + y(m.seen[k]) + '" r="4.2"/>'; });
      if (nr === 0) {
        svg += '<text class="hot" x="' + x(1) + '" y="' + (y(0.5) - 3) + '" text-anchor="middle">specific to the</text>'
          + '<text class="hot" x="' + x(1) + '" y="' + (y(0.5) + 12) + '" text-anchor="middle">training set</text>';
      }
      add(div, "div").innerHTML = svg + "</svg>";
      return { m, note, rest, svg: $("svg", div), cross: $(".cross", div) };
    });
    function show(k) {
      charts.forEach((c) => {
        c.cross.classList.toggle("on", k >= 0);
        c.note.textContent = k < 0 ? c.rest : "Takeover at " + c.m.s[k] + ": " + row(c.m, k);
        if (k >= 0) c.cross.setAttribute("transform", "translate(" + x(c.m.s[k]) + " 0)");
      });
    }
    charts.forEach((c) => {
      const pick = (ev) => {
        const r = c.svg.getBoundingClientRect(), at = ((ev.clientX - r.left) / r.width) * W, off = c.m.s.map((q) => Math.abs(x(q) - at));
        show(off.indexOf(Math.min(...off)));
      };
      c.svg.addEventListener("pointermove", pick);
      c.svg.addEventListener("pointerdown", pick);
      c.svg.addEventListener("pointerleave", (ev) => { if (ev.pointerType === "mouse") show(-1); });
    });

    const table = add($("#chart-table"), "table");
    add(table, "caption", "", "Share of samples that end on a reference image, and the gap in points with its 95% interval");
    const head = add(add(table, "thead"), "tr"), body = add(table, "tbody");
    add(head, "th", "", "Takeover").scope = "col";
    DATA.test.forEach((m) => { add(head, "th", "", m.title).scope = "col"; });
    DATA.test[0].s.forEach((q, k) => {
      const tr = add(body, "tr");
      add(tr, "th", "", String(q)).scope = "row";
      DATA.test.forEach((m) => add(tr, "td", "", row(m, k)));
    });
  })();

  $("#copy").addEventListener("click", async (ev) => {
    try {
      await navigator.clipboard.writeText($("#bibtex").textContent);
      ev.target.textContent = "Copied";
    } catch (err) {
      getSelection().selectAllChildren($("#bibtex"));
      ev.target.textContent = "Selected";
    }
    setTimeout(() => { ev.target.textContent = "Copy"; }, 1600);
  });
})();
