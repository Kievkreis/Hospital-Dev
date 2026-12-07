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
