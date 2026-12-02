// DECRU plugin scenes for the launch-motion-graphics engine (see the skill's references/extending.md).
// Both scenes are pure functions of t; randomness comes from env.rand in prepare; sizes come from env.u / W / H.
// Each scene reads ONE image (`src`, an atlas), because the engine preloads one src per scene.
(function () {
  const { scene, kit, Ease } = window.MG;
  const { p, pop, lerp, clamp, alpha, TAU } = kit;
  const ORB_R = 0.12 * 0.92;                         // the same radius as orbField, so heroWord's dot hands over cleanly

  // Draw a square tile (index k) of a 3-column atlas, clipped to a circle.
  function atlasCircle(ctx, img, k, cols, x, y, r, zoom) {
    if (!img) return;
    const T = img.width / cols, sx = (k % cols) * T, sy = Math.floor(k / cols) * T, z = zoom || 1;
    const inset = (T - T / z) / 2;
    ctx.save(); ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.clip();
    ctx.drawImage(img, sx + inset, sy + inset, T / z, T / z, x - r, y - r, 2 * r, 2 * r);
    ctx.restore();
  }

  // ------------------------------------------------------------------ photoOrbs
  // People as orbs, but every orb is a real look: the centre orb is the accent dot inherited from heroWord ("yours"),
  // and photo orbs (decru.co's brand images) pop in one by one, each sooner than the last, with a tiny style label.
  scene('photoOrbs', {
    defaults: { src: null, cols: 3, tiles: 6, labels: ['Yours…', 'Streetwear…', 'Minimal…', 'Tailored…', 'Avant-garde…', 'Classic…', 'Relaxed…'],
      radius: ORB_R, firstDelay: 0.14, interval: 0.15, accel: 0.86, labelSize: 0.04 },
    prepare(s, env) {
      const { W, H, u } = env, rnd = env.rand(3), land = W >= H;
      const cols = land ? 5 : 3, rows = land ? 3 : 5, cw = W / cols, ch = (H * 0.84) / rows;
      const cc = Math.floor(cols / 2), cr = Math.floor(rows / 2), cells = [];
      for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) if (!(c === cc && r === cr)) cells.push([c, r]);
      for (let i = cells.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [cells[i], cells[j]] = [cells[j], cells[i]]; }
      s._orbs = [{ x: W / 2, y: H / 2, first: true, t: -1, ang: Math.PI / 2 }];
      for (let k = 0; k < s.tiles; k++) {
        const [c, r] = cells[k];
        s._orbs.push({ x: W / 2 + (c - (cols - 1) / 2 + (rnd() - 0.5) * 0.24) * cw, y: H / 2 + (r - (rows - 1) / 2 + (rnd() - 0.5) * 0.16) * ch - u * 0.02,
          tile: k, zoom: 1.05 + rnd() * 0.15, drift: rnd() * TAU });
      }
      let tt = s.firstDelay, iv = s.interval;
      s._orbs.forEach((o, k) => { if (k) { o.t = tt; tt += iv; iv *= s.accel; } });
      const last = s._orbs[s._orbs.length - 1].t, limit = Math.max(0.3, env.dur - 0.5);
      if (last > limit) s._orbs.forEach(o => { if (o.t > 0) o.t = s.firstDelay + (o.t - s.firstDelay) * (limit - s.firstDelay) / (last - s.firstDelay); });
    },
    draw(ctx, t, s, env) {
      const { u, theme } = env, img = s.src && env.images[s.src], R = s.radius * u;
      s._orbs.forEach((o, k) => {
        const sc = o.first ? 1 : pop(t, o.t, 0.42, 1.55);
        if (sc <= 0) return;
        const fy = Math.sin(t * 1.3 + k * 1.7) * u * 0.004, x = o.x, y = o.y + fy, r = R * sc;
        if (o.first) kit.gradCircle(ctx, x, y, r, theme.accent, o.ang + t * 0.6);
        else {
          atlasCircle(ctx, img, o.tile, s.cols, x, y, r, o.zoom + 0.04 * p(t, o.t, env.dur, Ease.linear));   // slow push inside every orb
          ctx.strokeStyle = alpha(theme.ink, 0.08); ctx.lineWidth = Math.max(1, u * 0.0015);
          ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.stroke();
        }
        const label = s.labels[k % s.labels.length];
        kit.font(ctx, env, u * s.labelSize, 400, 'text');
        kit.revealChars(ctx, label, x, y + r + u * s.labelSize * 1.6, t, { start: o.first ? 0.08 : o.t + 0.12, cps: 34, size: u * s.labelSize,
          color: o.first ? theme.ink2 : theme.grey, align: 'center' });
      });
    },
  });

  // ------------------------------------------------------------------ snapSearch
  // Visual search, told with dots: a centred dot opens into the photo card; viewfinder corners close on the jacket; a
  // shutter flash; keypoint dots and lines read the garment; attribute chips pop in; the photo steps up into a small
  // circle while the app's real results screen rises; at the end everything implodes into one centred dot.
  // Atlas layout (search_atlas.jpg): the jacket photo (jw x jh) at the left, the results screen to its right.
  const KP = [[.34, .18], [.60, .18], [.23, .32], [.34, .43], [.52, .29], [.545, .36], [.625, .34], [.41, .44], [.40, .69], [.61, .67], [.67, .50]];
  const KE = [[0, 1], [0, 2], [2, 3], [1, 6], [4, 5], [5, 7], [6, 10], [7, 8], [6, 9]];
  scene('snapSearch', {
    defaults: { src: null, jw: 440, jh: 697, rw: 512, rh: 1113, chips: ['Jacket', 'Tailored', 'Neutral tone'],
      cap1: 'Snap a look.', cap2: 'Find the piece.', textSize: 0.055 },
    draw(ctx, t, s, env) {
      const { W, H, u, theme } = env, img = s.src && env.images[s.src], land = W >= H;
      const D = env.dur, tOpen = 0.05, tShut = 0.62, tRead = 0.8, tChips = 1.05, tSwap = 1.45, tImp = D - 0.42;
      // card geometry: full card, then (after the swap) a small circle at the top
      const cw = (land ? H * 0.5 : W * 0.56), ch = cw * s.jh / s.jw, cx = W / 2, cy = H * (land ? 0.47 : 0.43);
      const eo = p(t, tOpen, 0.5, Ease.outQuint), es = p(t, tSwap, 0.5, Ease.inOutQuint), ei = p(t, tImp, 0.42, Ease.inCubic);
      const dotR = u * 0.02;
      // implosion: everything scales toward the centre dot
      const imp = 1 - ei;
      ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(lerp(1, 0.04, ei), lerp(1, 0.04, ei)); ctx.translate(-W / 2, -H / 2);
      ctx.globalAlpha = clamp(imp * 1.4, 0, 1);
      // --- the photo: dot → rounded card → small circle at the top
      const sw = lerp(dotR * 2, cw, eo), sh = lerp(dotR * 2, ch, eo);
      const smallR = u * 0.1, scx = W / 2, scy = H * (land ? 0.2 : 0.16);
      const w = lerp(sw, smallR * 2, es), h = lerp(sh, smallR * 2, es), x = lerp(cx, scx, es), y = lerp(cy, scy, es);
      const rad = lerp(lerp(dotR, u * 0.018, eo), smallR, es);
      ctx.save();
      ctx.shadowColor = 'rgba(20,20,40,0.10)'; ctx.shadowBlur = u * 0.04; ctx.shadowOffsetY = u * 0.012;
      kit.rrect(ctx, x - w / 2, y - h / 2, w, h, rad); ctx.fillStyle = eo < 0.15 ? theme.ink : theme.card; ctx.fill();
      ctx.shadowColor = 'rgba(0,0,0,0)';
      if (img && eo > 0.15) {
        ctx.save(); kit.rrect(ctx, x - w / 2, y - h / 2, w, h, rad); ctx.clip();
        const z = 1 + 0.04 * p(t, 0, D, Ease.linear), dw = Math.max(w, h * s.jw / s.jh) * z, dh = dw * s.jh / s.jw;
        ctx.globalAlpha = clamp((eo - 0.15) / 0.4, 0, 1) * clamp(imp * 1.4, 0, 1);
        ctx.drawImage(img, 0, 0, s.jw, s.jh, x - dw / 2, y - dh / 2 + (dh - h) * 0.0, dw, dh);
        // the shutter flash
        const fl = p(t, tShut, 0.06, Ease.outQuad) * (1 - p(t, tShut + 0.06, 0.22, Ease.outQuad));
        if (fl > 0) { ctx.fillStyle = `rgba(255,255,255,${0.55 * fl})`; ctx.fillRect(x - w / 2, y - h / 2, w, h); }
        ctx.restore();
      }
      ctx.restore();
      // --- viewfinder corners, keypoints and the chip (only while the card is full size)
      const full = 1 - es, X = u => x - w / 2 + u * w, Y = v => y - h / 2 + v * h;
      if (full > 0.02 && eo > 0.9) {
        const ef = p(t, tShut - 0.22, 0.4, Ease.outExpo), off = (1 - ef) * u * 0.08, bl = u * 0.045, lw = Math.max(2, u * 0.004);
        const T0 = { x0: X(.17), y0: Y(.13), x1: X(.74), y1: Y(.48) };
        ctx.save(); ctx.globalAlpha = ef * full * clamp(imp * 1.4, 0, 1); ctx.strokeStyle = theme.ink; ctx.lineWidth = lw; ctx.lineCap = 'square';
        [[T0.x0 - off, T0.y0 - off, 1, 1], [T0.x1 + off, T0.y0 - off, -1, 1], [T0.x0 - off, T0.y1 + off, 1, -1], [T0.x1 + off, T0.y1 + off, -1, -1]].forEach(([bx, by, dx, dy]) => {
          ctx.beginPath(); ctx.moveTo(bx, by + dy * bl); ctx.lineTo(bx, by); ctx.lineTo(bx + dx * bl, by); ctx.stroke(); });
        ctx.restore();
        // keypoint lines draw, then the dots pop
        const K = KP.map(([a, b]) => [X(a), Y(b)]);
        ctx.save(); ctx.globalAlpha = full * clamp(imp * 1.4, 0, 1);
        KE.forEach(([i, j], n) => { const e = p(t, tRead + n * 0.025, 0.3, Ease.inOutCubic); if (e <= 0) return;
          kit.line(ctx, K[i][0], K[i][1], lerp(K[i][0], K[j][0], e), lerp(K[i][1], K[j][1], e), alpha(theme.accent[2], 0.75), Math.max(1.5, u * 0.0022)); });
        K.forEach(([kx, ky], n) => { const sc = pop(t, tRead - 0.04 + n * 0.03, 0.3, 1.8); if (sc <= 0) return;
          kit.circle(ctx, kx, ky, u * 0.009 * sc, theme.accent[2]); kit.circle(ctx, kx, ky, u * 0.009 * sc, null, '#FFFFFF', Math.max(1.5, u * 0.0025)); });
        ctx.restore();
      }
      // --- the real results screen rises after the swap
      if (es > 0 && img) {
        const rH = H * (land ? 0.62 : 0.56), rW = rH * s.rw / s.rh, rx = W / 2, ry = H * (land ? 0.6 : 0.56) + (1 - es) * u * 0.18;
        ctx.save(); ctx.globalAlpha = es * clamp(imp * 1.4, 0, 1);
        ctx.shadowColor = 'rgba(20,20,40,0.12)'; ctx.shadowBlur = u * 0.05; ctx.shadowOffsetY = u * 0.016;
        kit.rrect(ctx, rx - rW / 2, ry - rH / 2, rW, rH, u * 0.03); ctx.fillStyle = theme.card; ctx.fill(); ctx.shadowColor = 'rgba(0,0,0,0)';
        kit.rrect(ctx, rx - rW / 2, ry - rH / 2, rW, rH, u * 0.03); ctx.clip();
        const z = 1 + 0.03 * p(t, tSwap, D - tSwap, Ease.linear);
        ctx.drawImage(img, s.jw, 0, s.rw, s.rh, rx - rW * z / 2, ry - rH / 2, rW * z, rH * z);
        ctx.restore();
      }
      // --- chips: under the card, then they ride up beside the small circle
      kit.font(ctx, env, u * 0.036, 500, 'text', 0.02);
      const gap = u * 0.018, padX = u * 0.026, chH = u * 0.068;
      const widths = s.chips.map(c => ctx.measureText(c).width + padX * 2), tot = widths.reduce((a, b) => a + b, 0) + gap * (s.chips.length - 1);
      let cx0 = W / 2 - tot / 2;
      const chY = lerp(cy + ch / 2 + u * 0.06, scy + smallR + u * 0.05, es);
      s.chips.forEach((c, i) => {
        const sc = pop(t, tChips + i * 0.09, 0.32, 1.6); if (sc <= 0) { cx0 += widths[i] + gap; return; }
        const bw = widths[i], bx = cx0 + bw / 2;
        ctx.save(); ctx.globalAlpha = clamp(imp * 1.4, 0, 1); ctx.translate(bx, chY); ctx.scale(sc, sc);
        kit.rrect(ctx, -bw / 2, -chH / 2, bw, chH, chH / 2); ctx.fillStyle = i === 0 ? theme.ink : theme.card; ctx.fill();
        if (i) { ctx.strokeStyle = theme.hairline; ctx.lineWidth = Math.max(1, u * 0.0015); ctx.stroke(); }
        ctx.fillStyle = i === 0 ? '#FFFFFF' : theme.ink; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(c, 0, u * 0.002); ctx.restore();
        cx0 += bw + gap;
      });
      ctx.textBaseline = 'alphabetic';
      // --- captions (UI scale), one per phase
      kit.font(ctx, env, u * s.textSize, 400, 'text', -0.01);
      const capY = land ? H * 0.9 : H * 0.88;
      const a1 = (1 - p(t, tSwap - 0.2, 0.18, Ease.inQuad)) * clamp(imp * 1.4, 0, 1);
      if (a1 > 0.001) kit.revealWords(ctx, s.cap1, W / 2, capY, t, { start: 0.3, gap: 0.1, align: 'center', from: theme.faint, to: theme.ink, alpha: a1 });
      if (t > tSwap) kit.revealWords(ctx, s.cap2, W / 2, capY, t, { start: tSwap + 0.1, gap: 0.1, align: 'center', from: theme.faint, to: theme.ink, alpha: clamp(imp * 1.4, 0, 1) });
      ctx.globalAlpha = 1;
      ctx.restore();
      // the dot the implosion leaves behind
      if (ei > 0) { ctx.save(); ctx.globalAlpha = clamp((ei - 0.3) / 0.4, 0, 1); kit.gradCircle(ctx, W / 2, H / 2, dotR * lerp(0.6, 1.4, ei), theme.accent); ctx.restore(); }
      // the opening dot
      if (eo < 0.2) { ctx.save(); ctx.globalAlpha = 1 - eo / 0.2; kit.gradCircle(ctx, W / 2, cy, dotR * pop(t, 0, 0.2, 1.4), theme.accent); ctx.restore(); }
    },
  });

  // ------------------------------------------------------------------ decruLogo
  // The reveal, calm: the real DECRU wordmark (Montserrat SemiBold, -0.055em, capital), the tagline word by word, the URL.
  // A slow breathing scale keeps the hold alive; nothing else moves.
  scene('decruLogo', {
    defaults: { name: 'DECRU', size: 0.24, tagline: 'Fashion, found. Not fed.', url: 'decru.co', taglineSize: 0.056, urlSize: 0.04 },
    draw(ctx, t, s, env) {
      const { W, H, u, theme } = env, size = s.size * u;
      const e = p(t, 0, 0.8, Ease.outCubic), sc = lerp(1.05, 1, e) * (1 + 0.012 * p(t, 0.8, env.dur, Ease.linear));
      const cy = H / 2 - size * 0.25;
      ctx.save(); ctx.translate(W / 2, cy); ctx.scale(sc, sc);
      kit.font(ctx, env, size, 600, 'display', -0.055);
      ctx.fillStyle = theme.ink; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.globalAlpha = e;
      ctx.fillText(s.name, 0, 0); ctx.restore(); ctx.globalAlpha = 1;
      kit.font(ctx, env, s.taglineSize * u, 400, 'text', -0.01);
      kit.revealWords(ctx, s.tagline, W / 2, cy + size * 0.95, t, { start: 0.45, gap: 0.1, align: 'center', from: theme.faint, to: theme.ink2 });
      kit.font(ctx, env, s.urlSize * u, 500, 'text', 0.12);
      ctx.globalAlpha = p(t, 0.95, 0.4); ctx.fillStyle = theme.grey; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
      ctx.fillText(s.url.toUpperCase(), W / 2, cy + size * 0.95 + u * 0.16); ctx.globalAlpha = 1;
    },
  });
})();
