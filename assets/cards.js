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

/* Mobile menu: the cross closes and reopens the panel; "More" opens its links in place. */
document.querySelectorAll("[data-mmenu]").forEach(m => { const t = m.querySelector("[data-mmenu-toggle]"), ic = n => '<svg class="h-icon" aria-hidden="true"><use href="assets/icons/sprite.svg#' + n + '"/></svg>', burger = '<svg class="h-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>';
  t.addEventListener("click", () => { const closed = m.classList.toggle("is-closed"); t.setAttribute("aria-expanded", !closed); t.setAttribute("aria-label", closed ? "Open menu" : "Close menu"); t.innerHTML = closed ? burger : ic("x"); });
  const more = m.querySelector("[data-mmenu-more]"); more.addEventListener("click", () => more.setAttribute("aria-expanded", more.getAttribute("aria-expanded") !== "true")); });
/* Toast: appears bottom right, leaves after 4 seconds or when dismissed. */
document.addEventListener("click", e => { const x = e.target.closest(".h-toast > button"); if (x && !x.closest(".h-toasts--static")) { const t = x.parentElement; t.classList.add("is-out"); setTimeout(() => t.remove(), 200); } const b = e.target.closest("[data-toast]"); if (!b) return; let box = document.querySelector(".h-toasts:not(.h-toasts--static)"); if (!box) { box = document.createElement("div"); box.className = "h-toasts"; document.body.append(box); } const t = document.createElement("div"); t.className = "h-toast h-toast--success"; t.setAttribute("role", "status"); t.innerHTML = '<i><svg class="h-icon" aria-hidden="true"><use href="assets/icons/sprite.svg#check"/></svg></i><span></span><button type="button" aria-label="Dismiss"><svg class="h-icon" aria-hidden="true"><use href="assets/icons/sprite.svg#x"/></svg></button>'; t.querySelector("span").textContent = b.dataset.toast; box.append(t); setTimeout(() => { t.classList.add("is-out"); setTimeout(() => t.remove(), 200); }, 4000); });
/* Date picker: one sample month. Weekends and one weekday are unavailable; choosing a day lists its times. */
document.querySelectorAll("[data-cal]").forEach(cal => { const times = document.querySelector("[data-cal-times]"), ic = n => '<svg class="h-icon" aria-hidden="true"><use href="assets/icons/sprite.svg#' + n + '"/></svg>'; const base = new Date(2026, 8, 1), today = 7; let off = 0, sel = 11;
  const draw = () => { const d = new Date(base.getFullYear(), base.getMonth() + off, 1), days = new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate(), lead = (d.getDay() + 6) % 7; let h = '<div class="h-cal__head">' + d.toLocaleString("en-US", { month: "long", year: "numeric" }) + '<span><button type="button" data-step="-1" aria-label="Previous month"' + (off === 0 ? " disabled" : "") + ">" + ic("chevron-left") + '</button><button type="button" data-step="1" aria-label="Next month"' + (off === 2 ? " disabled" : "") + ">" + ic("chevron-right") + '</button></span></div><div class="h-cal__grid">' + ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"].map(x => "<span>" + x + "</span>").join("") + "<i></i>".repeat(lead);
    for (let n = 1; n <= days; n++) { const wd = (lead + n - 1) % 7, offDay = wd > 4 || (off === 0 && (n < today || n === 10)); h += '<button type="button" data-day="' + n + '"' + (offDay ? " disabled" : "") + (off === 0 && n === today ? ' class="is-today"' : "") + ' aria-pressed="' + (n === sel) + '">' + n + "</button>"; } cal.innerHTML = h + "</div>";
    if (times) { const label = sel ? new Date(d.getFullYear(), d.getMonth(), sel).toLocaleString("en-US", { weekday: "long", month: "long", day: "numeric" }) : "Choose a day"; times.innerHTML = "<p>" + label + "</p>" + (sel ? ["08:00 AM", "08:30 AM", "09:00 AM", "10:30 AM", "11:00 AM", "12:30 PM"].map(t => '<button class="h-slot h-slot--time" type="button" aria-pressed="false">' + t + "</button>").join("") : ""); } };
  cal.addEventListener("click", e => { const st = e.target.closest("[data-step]"), dy = e.target.closest("[data-day]"); if (st && !st.disabled) { off += +st.dataset.step; sel = 0; draw(); } else if (dy && !dy.disabled) { sel = +dy.dataset.day; draw(); } });
  if (times) times.addEventListener("click", e => { const b = e.target.closest(".h-slot"); if (b) times.querySelectorAll(".h-slot").forEach(x => x.setAttribute("aria-pressed", x === b)); }); draw(); });

/* Review: arrows step through the quotes and wrap around; the counter follows. */
document.querySelectorAll("[data-review]").forEach(r => { const slides = [...r.querySelectorAll(".h-review__slide")], count = r.querySelector(".h-review__count"); let i = 0; const pad = n => String(n).padStart(2, "0");
  r.addEventListener("click", e => { const b = e.target.closest("button[data-dir]"); if (!b) return; i = (i + +b.dataset.dir + slides.length) % slides.length; slides.forEach((s, k) => { s.hidden = k !== i; }); count.textContent = pad(i + 1) + " / " + pad(slides.length); }); });

/* Map: choosing a pin fills the map card; zoom has three steps. */
document.querySelectorAll("[data-map]").forEach(map => { const card = map.querySelector(".h-mapcard"), layer = map.querySelector(".h-map__layer"), pins = [...map.querySelectorAll("button.h-pin")], zin = map.querySelector('[data-zoom="1"]'), zout = map.querySelector('[data-zoom="-1"]'); let z = 0;
  const set = (k, v) => { const el = card.querySelector('[data-f="' + k + '"]'); if (el) el.textContent = v; };
  pins.forEach(p => p.addEventListener("click", () => { pins.forEach(x => x.setAttribute("aria-pressed", x === p)); set("name", p.dataset.name); set("spec", p.dataset.spec); set("rate", p.dataset.rate); set("dist", p.dataset.dist); card.hidden = false; card.classList.remove("is-swap"); void card.offsetWidth; card.classList.add("is-swap"); }));
  const zoom = () => { layer.style.transform = "scale(" + (1 + z * .25) + ")"; pins.forEach(p => { p.style.scale = String(1 / (1 + z * .25)); }); zin.disabled = z === 2; zout.disabled = z === 0; };
  map.querySelectorAll("[data-zoom]").forEach(b => b.addEventListener("click", () => { z = Math.max(0, Math.min(2, z + +b.dataset.zoom)); zoom(); })); zoom(); });
/* Several locations: the chosen row moves the pin. */
document.querySelectorAll("[data-loc]").forEach(loc => { const pin = loc.querySelector(".h-pin"), rows = [...loc.querySelectorAll('[role="radio"]')]; rows.forEach(r => r.addEventListener("click", () => { rows.forEach(x => x.setAttribute("aria-checked", x === r)); pin.style.left = r.dataset.x + "%"; pin.style.top = r.dataset.y + "%"; })); });

/* Map card: the cross closes it and clears the chosen pin. */
document.addEventListener("click", e => { const x = e.target.closest("[data-mapcard-close]"); if (!x) return; const card = x.closest(".h-mapcard"); card.hidden = true; card.closest("[data-map]").querySelectorAll("button.h-pin").forEach(p => p.setAttribute("aria-pressed", "false")); });
