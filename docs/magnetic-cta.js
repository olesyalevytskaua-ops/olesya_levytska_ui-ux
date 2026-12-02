/* Magnetic CTA + scoped wand cursor. No dependencies.
   [data-magnet] → the element follows the pointer and springs back on leave.
   [data-wand]   → wand cursor + spark trail, active only inside that element.
   Both are skipped on touch devices; motion is skipped with prefers-reduced-motion. */
(() => {
  const finePointer = matchMedia("(pointer: fine)").matches;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!finePointer) return;

  /* ---------- Magnetic ---------- */
  const STRENGTH_X = 0.3;
  const STRENGTH_Y = 0.4;
  const LABEL_DEPTH = 0.35;
  const EASE = 0.15;

  function magnet(el) {
    const label = el.querySelector(".m-cta__label");
    let tx = 0, ty = 0, x = 0, y = 0, raf = null;

    const tick = () => {
      x += (tx - x) * EASE;
      y += (ty - y) * EASE;
      el.style.translate = `${x}px ${y}px`;
      if (label) label.style.translate = `${x * LABEL_DEPTH}px ${y * LABEL_DEPTH}px`;
      raf = Math.abs(tx - x) > 0.05 || Math.abs(ty - y) > 0.05 ? requestAnimationFrame(tick) : null;
    };
    const run = () => { if (!raf) raf = requestAnimationFrame(tick); };

    el.addEventListener("pointermove", (e) => {
      const r = el.getBoundingClientRect();
      const cx = r.left - x + r.width / 2;
      const cy = r.top - y + r.height / 2;
      tx = (e.clientX - cx) * STRENGTH_X;
      ty = (e.clientY - cy) * STRENGTH_Y;
      run();
    });
    el.addEventListener("pointerleave", () => { tx = 0; ty = 0; run(); });
  }

  if (!reduced) document.querySelectorAll("[data-magnet]").forEach(magnet);

  /* ---------- Wand (scoped to [data-wand]) ---------- */
  const zones = document.querySelectorAll("[data-wand]");
  if (!zones.length) return;

  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">
    <line x1="9" y1="9" x2="29" y2="29" stroke="#17151c" stroke-width="5" stroke-linecap="round"/>
    <line x1="9" y1="9" x2="29" y2="29" stroke="#f7f2ea" stroke-width="3" stroke-linecap="round"/>
    <line x1="24" y1="24" x2="29" y2="29" stroke="#6f55c8" stroke-width="3" stroke-linecap="round"/>
    <path d="M7 0 L8.6 5.4 L14 7 L8.6 8.6 L7 14 L5.4 8.6 L0 7 L5.4 5.4 Z" fill="#fde68a" stroke="#17151c" stroke-width=".8"/>
  </svg>`;
  const cursor = `url("data:image/svg+xml,${encodeURIComponent(svg)}") 7 7`;
  const style = document.createElement("style");
  style.textContent = `[data-wand], [data-wand] * { cursor: ${cursor}, auto; }
    [data-wand] a, [data-wand] button, [data-wand] video { cursor: ${cursor}, pointer; }`;
  document.head.appendChild(style);

  if (reduced) return;

  const COLORS = ["#a78bfa", "#2fd0dc", "#f0abfc", "#fde68a", "#ffffff"];
  const MAX_SPARKS = 40;
  const rnd = (a, b) => a + Math.random() * (b - a);
  let live = 0;

  function spark(x, y, dx, dy) {
    if (live >= MAX_SPARKS) return;
    live++;
    const size = 12;
    const filled = Math.random() < 0.6;
    const s = document.createElement("span");
    s.className = "m-spark";
    s.setAttribute("aria-hidden", "true");
    s.style.left = `${x - size / 2}px`;
    s.style.top = `${y - size / 2}px`;
    s.style.color = COLORS[(Math.random() * COLORS.length) | 0];
    s.innerHTML = `<svg width="${size}" height="${size}" viewBox="0 0 24 24"><path d="M12 0 L14.6 9.4 L24 12 L14.6 14.6 L12 24 L9.4 14.6 L0 12 L9.4 9.4 Z" fill="${filled ? "currentColor" : "none"}" stroke="currentColor" stroke-width="${filled ? 0 : 1.6}" stroke-linejoin="round"/></svg>`;
    document.body.appendChild(s);
    s.animate([
      { transform: `translate(0,0) rotate(0) scale(${rnd(0.7, 1.2)})`, opacity: 1 },
      { transform: `translate(${dx}px,${dy}px) rotate(${rnd(-160, 160)}deg) scale(0)`, opacity: 0 }
    ], { duration: rnd(700, 1100), easing: "cubic-bezier(.2,.7,.4,1)" }).onfinish = () => { s.remove(); live--; };
  }

  zones.forEach((zone) => {
    let last = 0, lx = 0, ly = 0;
    zone.addEventListener("pointermove", (e) => {
      const now = performance.now();
      if (now - last < 45 || Math.hypot(e.clientX - lx, e.clientY - ly) < 14) return;
      last = now; lx = e.clientX; ly = e.clientY;
      spark(e.clientX, e.clientY, rnd(-18, 18), rnd(18, 42));
    }, { passive: true });
  });
})();
