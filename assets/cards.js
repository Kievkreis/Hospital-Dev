/* Provider card behaviour: pick a day, then a time, then the booking bar appears. */
document.querySelectorAll("[data-provider]").forEach(card => {
  const [days, times, foot] = card.querySelectorAll(".h-provider__sec"), book = card.querySelector("[data-book]");
  let day = null, time = null;
  const press = (group, btn) => group.querySelectorAll(".h-slot").forEach(b => b.setAttribute("aria-pressed", b === btn));
  const sync = () => { times.hidden = !day; foot.hidden = !(day && time); if (day && time) book.textContent = `Book ${day}, ${time}`; };
  days.addEventListener("click", e => { const b = e.target.closest(".h-slot"); if (!b || b.disabled) return; press(days, b); day = b.dataset.day; time = null; press(times, null); sync(); });
  times.addEventListener("click", e => { const b = e.target.closest(".h-slot"); if (!b) return; press(times, b); time = b.textContent.trim(); sync(); });
  card.querySelectorAll(".h-slot[aria-pressed='true']").forEach(b => { if (b.dataset.day) day = b.dataset.day; else time = b.textContent.trim(); });
  sync();
});
document.querySelectorAll("[data-treat-group]").forEach(g => g.addEventListener("click", e => { const b = e.target.closest(".h-treat"); if (b) g.querySelectorAll(".h-treat").forEach(x => x.setAttribute("aria-pressed", x === b && x.getAttribute("aria-pressed") !== "true")); }));
/* Dropdown: click to open and close, pick an item, Escape or a click outside closes. */
document.querySelectorAll("[data-dropdown]").forEach(dd => {
  const btn = dd.querySelector(".h-dropdown__trigger"), menu = dd.querySelector(".h-menu"), val = dd.querySelector("[data-value]"), items = [...menu.querySelectorAll(".h-menu__item")];
  const set = open => { btn.setAttribute("aria-expanded", open); menu.hidden = !open; };
  btn.addEventListener("click", () => { const open = btn.getAttribute("aria-expanded") !== "true"; document.querySelectorAll("[data-dropdown] .h-dropdown__trigger[aria-expanded='true']").forEach(b => b !== btn && b.click()); set(open); });
  const pick = it => { items.forEach(x => x.setAttribute("aria-selected", x === it)); val.textContent = it.textContent.trim(); set(false); btn.focus(); };
  items.forEach(it => { it.addEventListener("click", () => pick(it)); it.addEventListener("keydown", e => { const i = items.indexOf(it); if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pick(it); } else if (e.key === "ArrowDown") { e.preventDefault(); items[Math.min(i + 1, items.length - 1)].focus(); } else if (e.key === "ArrowUp") { e.preventDefault(); items[Math.max(i - 1, 0)].focus(); } }); });
  btn.addEventListener("keydown", e => { if (e.key === "ArrowDown") { e.preventDefault(); set(true); (items.find(x => x.getAttribute("aria-selected") === "true") || items[0]).focus(); } });
  dd.addEventListener("keydown", e => { if (e.key === "Escape") { set(false); btn.focus(); } });
  document.addEventListener("click", e => { if (!dd.contains(e.target)) set(false); });
});
/* Pagination dots: click a dot to go to that slide. */
document.querySelectorAll(".h-dots").forEach(g => g.addEventListener("click", e => { const b = e.target.closest("button"); if (b) g.querySelectorAll("button").forEach(x => x === b ? x.setAttribute("aria-current", "true") : x.removeAttribute("aria-current")); }));

/* Mobile provider card: pick a day in the sideways row; the row can be dragged with a mouse as well as swiped. */
document.querySelectorAll("[data-provider-m]").forEach(card => { const row = card.querySelector(".h-slots"); row.addEventListener("click", e => { const b = e.target.closest(".h-slot"); if (!b || b.disabled || row.dataset.moved === "1") return; row.querySelectorAll(".h-slot").forEach(x => x.setAttribute("aria-pressed", x === b)); }); });
document.querySelectorAll("[data-slider]").forEach(row => {
  let down = false, x0 = 0, s0 = 0;
  const edge = () => row.classList.toggle("is-end", row.scrollLeft + row.clientWidth >= row.scrollWidth - 2);
  row.addEventListener("scroll", edge, { passive: true }); edge();
  row.addEventListener("pointerdown", e => { if (e.pointerType !== "mouse") return; down = true; x0 = e.clientX; s0 = row.scrollLeft; row.dataset.moved = "0"; });
  window.addEventListener("pointermove", e => { if (!down) return; const dx = e.clientX - x0; if (Math.abs(dx) > 4) { row.dataset.moved = "1"; row.classList.add("is-drag"); } row.scrollLeft = s0 - dx; });
  window.addEventListener("pointerup", () => { if (!down) return; down = false; row.classList.remove("is-drag"); setTimeout(() => { row.dataset.moved = "0"; }, 0); });
});
/* Rating input: the chosen stars fill in turn and the clicked one bursts. Clicking the same star again clears it. */
document.querySelectorAll("[data-m-stars]").forEach(g => {
  const btns = [...g.querySelectorAll("button")], out = g.parentElement.querySelector(".h-stars__value"); let val = 0;
  const paint = () => btns.forEach((b, i) => { b.classList.toggle("is-on", i < val); b.setAttribute("aria-checked", i === val - 1); });
  btns.forEach((b, i) => {
    b.addEventListener("click", () => {
      const prev = val; val = val === i + 1 ? 0 : i + 1;
      btns.forEach((x, k) => { x.classList.remove("is-pop", "is-burst", "is-hover"); x.style.setProperty("--i", Math.max(0, k - Math.min(prev, val))); });
      void g.offsetWidth; paint();
      if (val > prev) { btns.forEach((x, k) => { if (k >= prev && k < val) x.classList.add("is-pop"); }); b.classList.add("is-burst"); }
      if (out) out.textContent = val ? val + " out of 5" : "Tap to rate";
    });
    b.addEventListener("pointerenter", () => btns.forEach((x, k) => x.classList.toggle("is-hover", k <= i && k >= val)));
  });
  g.addEventListener("pointerleave", () => btns.forEach(x => x.classList.remove("is-hover")));
});

/* Size tabs on the design system page: show the panel that matches the pressed tab. */
document.querySelectorAll("[data-tabs]").forEach(t => { const btns = [...t.querySelectorAll(".ds-tabs button")], panels = [...t.querySelectorAll("[data-tab-panel]")]; btns.forEach((b, i) => b.addEventListener("click", () => panels.forEach((p, k) => { p.hidden = k !== i; }))); });

/* Accordion: one item open at a time. */
document.querySelectorAll("[data-acc]").forEach(acc => acc.addEventListener("click", e => { const q = e.target.closest(".h-acc__q"); if (!q) return; const item = q.parentElement, open = !item.classList.contains("is-open"); acc.querySelectorAll(".h-acc__item").forEach(i => { i.classList.remove("is-open"); i.querySelector(".h-acc__q").setAttribute("aria-expanded", "false"); }); if (open) { item.classList.add("is-open"); q.setAttribute("aria-expanded", "true"); } }));
/* Pagination with page numbers: first, last, the current page and its neighbours, with gaps. */
document.querySelectorAll("[data-pages]").forEach(nav => { const total = +nav.dataset.pages; let cur = 1; const ic = n => '<svg class="h-icon" aria-hidden="true"><use href="assets/icons/sprite.svg#' + n + '"/></svg>';
  const draw = () => { const show = new Set([1, total, cur - 1, cur, cur + 1].filter(n => n >= 1 && n <= total)); if (cur <= 2) show.add(3); if (cur >= total - 1) show.add(total - 2); let h = '<button type="button" data-go="' + (cur - 1) + '" aria-label="Previous page"' + (cur === 1 ? " disabled" : "") + ">" + ic("chevron-left") + "</button>", prev = 0; [...show].sort((a, b) => a - b).forEach(n => { if (n - prev > 1) h += '<span aria-hidden="true">…</span>'; h += '<button type="button" data-go="' + n + '"' + (n === cur ? ' aria-current="page"' : "") + ' aria-label="Page ' + n + '">' + n + "</button>"; prev = n; }); h += '<button type="button" data-go="' + (cur + 1) + '" aria-label="Next page"' + (cur === total ? " disabled" : "") + ">" + ic("chevron-right") + "</button>"; nav.innerHTML = h; };
  nav.addEventListener("click", e => { const b = e.target.closest("button[data-go]"); if (!b || b.disabled) return; cur = +b.dataset.go; draw(); }); draw(); });
/* Country tabs */
document.querySelectorAll("[data-ctabs]").forEach(t => t.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; t.querySelectorAll("button").forEach(x => x.setAttribute("aria-selected", x === b)); }));
/* Dialog: the preview is copied into a real <dialog> so Esc, focus and the dimmed page behave as in the product. */
document.querySelectorAll("[data-dialog-open]").forEach(btn => btn.addEventListener("click", () => { const src = document.querySelector("[data-dialog-src]"); const d = document.createElement("dialog"); d.className = "h-dialog"; d.setAttribute("aria-label", "Change profile photo"); d.innerHTML = src.innerHTML; document.body.append(d); d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-dialog-close]")) d.close(); }); d.addEventListener("close", () => { d.remove(); btn.focus(); }); d.showModal(); }));
/* Upload area: show the dragged-over state while a file is over it. */
document.addEventListener("dragover", e => { const z = e.target.closest && e.target.closest("[data-drop]"); if (z) { e.preventDefault(); z.classList.add("is-over"); } });
["dragleave", "drop"].forEach(ev => document.addEventListener(ev, e => { const z = e.target.closest && e.target.closest("[data-drop]"); if (z) { e.preventDefault(); z.classList.remove("is-over"); } }));
/* Chat field: send is available only when there is text. */
document.querySelectorAll("[data-composer]").forEach(f => { const i = f.querySelector("input"), s = f.querySelector("[type=submit]"); i.addEventListener("input", () => { s.disabled = !i.value.trim(); }); f.addEventListener("submit", e => { e.preventDefault(); i.value = ""; s.disabled = true; }); });
