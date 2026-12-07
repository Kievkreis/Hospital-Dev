/* Provider card behaviour: pick a day, then a time, then the booking bar appears. */
document.querySelectorAll("[data-provider]").forEach(card => {
  const [days, times, foot] = card.querySelectorAll(".h-provider__sec"), book = card.querySelector("[data-book]");
  let day = null, time = null;
  const press = (group, btn) => group.querySelectorAll(".h-slot").forEach(b => b.setAttribute("aria-pressed", b === btn));
  const sync = () => { times.hidden = !day; foot.hidden = !(day && time); if (day && time) book.textContent = `Book ${day}, ${time}`; };
  days.addEventListener("click", e => { const b = e.target.closest(".h-slot"); if (!b || b.disabled) return; press(days, b); day = b.dataset.day; time = null; press(times, null); sync(); });
  times.addEventListener("click", e => { const b = e.target.closest(".h-slot"); if (!b) return; press(times, b); time = b.textContent.trim(); sync(); });
  card.querySelectorAll(".h-seg").forEach(seg => seg.addEventListener("click", e => { const b = e.target.closest("button"); if (b) seg.querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", x === b)); }));
  card.querySelectorAll(".h-slot[aria-pressed='true']").forEach(b => { if (b.dataset.day) day = b.dataset.day; else time = b.textContent.trim(); });
  sync();
});
document.querySelectorAll("[data-treat-group]").forEach(g => g.addEventListener("click", e => { const b = e.target.closest(".h-treat"); if (b) g.querySelectorAll(".h-treat").forEach(x => x.setAttribute("aria-pressed", x === b && x.getAttribute("aria-pressed") !== "true")); }));
