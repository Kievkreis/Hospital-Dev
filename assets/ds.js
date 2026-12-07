// Design system page: renders the repetitive parts (ramps, token table, state matrices, icon grid) from data.
(() => {
  const $ = (s) => document.querySelector(s);
  const el = (tag, attrs = {}, html = '') => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
    n.innerHTML = html;
    return n;
  };
  const icon = (name, extra = '') => `<svg class="h-icon ${extra}" aria-hidden="true"><use href="assets/icons/sprite.svg#${name}"/></svg>`;
  const css = getComputedStyle(document.documentElement);
  const val = (v) => css.getPropertyValue(v).trim();

  // copy feedback
  const toast = $('#toast');
  let timer;
  const copy = async (text, label) => {
    try { await navigator.clipboard.writeText(text); toast.textContent = `Copied ${label || text}`; }
    catch { toast.textContent = text; }
    toast.classList.add('is-on');
    clearTimeout(timer);
    timer = setTimeout(() => toast.classList.remove('is-on'), 1600);
  };
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-copy]');
    if (b) copy(b.dataset.copy, b.dataset.copyLabel);
  });

  // primitive ramps
  const steps = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950];
  const ramps = [['Brand Blue', 'blue'], ['Navy', 'navy'], ['Coral', 'coral'], ['Green', 'green'], ['Orange', 'orange'], ['Red', 'red']];
  const rampsEl = $('#ramps');
  for (const [name, key] of ramps) {
    const row = el('div', { class: 'ramp' }, `<div class="ramp__name">${name}</div>`);
    for (const s of steps) {
      const hex = val(`--${key}-${s}`);
      if (!hex) continue;
      row.append(el('button', { class: 'sw', 'data-copy': `var(--${key}-${s})`, title: `${name} ${s}` },
        `<span class="sw__chip" style="background:${hex}"></span><span class="sw__step">${s}</span><span class="sw__hex">${hex}</span>`));
    }
    if (key === 'blue') {
      row.append(el('button', { class: 'sw sw--extra', 'data-copy': 'var(--blue-550)', title: 'Brand Blue 550' },
        `<span class="sw__chip" style="background:${val('--blue-550')}"></span><span class="sw__step">550 · focus</span><span class="sw__hex">${val('--blue-550')}</span>`));
    }
    rampsEl.append(row);
  }
  const neutral = el('div', { class: 'ramp' }, '<div class="ramp__name">Neutral</div>');
  for (const [k, label] of [['white', 'white'], ['neutral-50', '50']]) {
    neutral.append(el('button', { class: 'sw', 'data-copy': `var(--${k})` },
      `<span class="sw__chip" style="background:${val('--' + k)}"></span><span class="sw__step">${label}</span><span class="sw__hex">${val('--' + k)}</span>`));
  }
  rampsEl.append(neutral);

  // semantic tokens
  const tokens = [
    ['surface-page', 'Neutral white', 'Page background, cards, fields'],
    ['surface-subtle', 'Neutral 50', 'Header bar, quiet sections'],
    ['surface-tinted', 'Brand Blue 50', 'Selected rows, highlighted areas'],
    ['surface-brand', 'Brand Blue 600', 'Footer, brand sections'],
    ['surface-brand-strong', 'Brand Blue 700', 'Deeper brand areas'],
    ['text-primary', 'Navy 900', 'Main text, strong labels'],
    ['text-heading', 'Navy 700', 'Card titles, field labels'],
    ['text-secondary', 'Navy 600', 'Body copy, navigation'],
    ['text-muted', 'Navy 500', 'Supporting text, placeholders'],
    ['text-subtle', 'Navy 400', 'Large or decorative text only'],
    ['text-placeholder', 'Navy 300', 'Do not use for text: contrast too low'],
    ['text-brand', 'Brand Blue 600', 'Links, active navigation'],
    ['text-accent', 'Brand Blue 550', 'Accents'],
    ['text-inverse', 'Neutral white', 'Text on brand surfaces'],
    ['icon-default', 'Navy 600', 'Icons'],
    ['border-default', 'Navy 200', 'Controls, menus'],
    ['border-subtle', 'Navy 100', 'Dividers, fields, cards'],
    ['border-focus', 'Brand Blue 550', 'Focus ring, active field'],
    ['action-primary-bg-default', 'Brand Blue 600', 'Primary button'],
    ['action-primary-bg-hover', 'Brand Blue 700', 'Primary button, hover'],
    ['action-primary-bg-pressed', 'Brand Blue 800', 'Primary button, pressed'],
    ['action-secondary-bg-hover', 'Brand Blue 50', 'Secondary button, hover'],
    ['action-secondary-bg-pressed', 'Brand Blue 100', 'Secondary button, pressed'],
    ['action-ghost-bg-hover', 'Navy 50', 'Ghost button and menu item, hover'],
    ['action-ghost-bg-pressed', 'Navy 100', 'Ghost button, pressed'],
    ['action-neutral-bg-default', 'Neutral 50', 'Neutral icon button'],
    ['action-disabled-bg', 'Navy 100', 'Disabled fill'],
    ['action-disabled-content', 'Navy 400', 'Disabled label'],
    ['action-disabled-border', 'Navy 200', 'Disabled outline'],
    ['status-success-bg', 'Green 50', 'Success background'],
    ['status-success-content', 'Green 700', 'Success text'],
    ['status-success-accent', 'Green 500', 'Success dot, icon'],
    ['status-warning-bg', 'Orange 50', 'Warning background'],
    ['status-warning-content', 'Orange 700', 'Warning text'],
    ['status-warning-accent', 'Orange 500', 'Warning dot, icon'],
    ['status-error-bg', 'Red 50', 'Error background'],
    ['status-error-content', 'Red 700', 'Error text'],
    ['status-error-accent', 'Red 500', 'Error dot, icon, field border'],
  ];
  const groups = [['Surface', 'surface-'], ['Text and icon', 'text-', 'icon-'], ['Border', 'border-'], ['Action', 'action-'], ['Status', 'status-']];
  const acc = $('#tokens');
  const probe = el('span');
  document.body.append(probe);
  for (const [title, ...prefixes] of groups) {
    const items = tokens.filter(([n]) => prefixes.some((p) => n.startsWith(p)));
    const rows = items.map(([name, ref, use]) => {
      probe.style.color = `var(--color-${name})`;
      return `<tr><td><span class="chip" style="background:${getComputedStyle(probe).color}"></span></td>
        <td><button data-copy="var(--color-${name})"><code>--color-${name}</code></button></td><td>${ref}</td><td>${use}</td></tr>`;
    }).join('');
    const dots = items.slice(0, 6).map(([name]) => `<i style="background:var(--color-${name})"></i>`).join('');
    acc.append(el('details', { class: 'acc__item' }, `<summary><span class="acc__title">${title}</span><span class="acc__dots">${dots}</span><span class="acc__count">${items.length} tokens</span>${icon('chevron-down')}</summary>
      <table class="tokens"><thead><tr><th></th><th>Token</th><th>Points to</th><th>Use</th></tr></thead><tbody>${rows}</tbody></table>`));
  }
  probe.remove();

  // scales
  const sp = $('#spacing-scale');
  for (const s of [2, 4, 8, 12, 16, 20, 24, 32, 40, 48, 56, 64, 72, 80, 120]) {
    sp.append(el('figure', {}, `<div class="bar" style="height:${s}px"></div>${s}`));
  }
  const rd = $('#radius-scale');
  for (const r of [2, 4, 8, 12, 16, 20, 24, 'full']) {
    rd.append(el('figure', {}, `<div class="rad" style="border-radius:var(--radius-${r})"></div>${r}`));
  }

  // state matrices
  const states = [['Default', ''], ['Hover', 'is-hover'], ['Pressed', 'is-pressed'], ['Focused', 'is-focus'], ['Disabled', 'disabled']];
  const head = `<thead><tr><th></th>${states.map(([s]) => `<th>${s}</th>`).join('')}</tr></thead>`;
  const matrix = (target, rows, cell) => {
    $(target).innerHTML = head + '<tbody>' + rows.map(([label, mod]) =>
      `<tr${mod === 'inverse' ? ' class="on-brand"' : ''}><th>${label}</th>${states.map(([, st]) => `<td>${cell(mod, st)}</td>`).join('')}</tr>`).join('') + '</tbody>';
  };
  matrix('#btn-matrix', [['Primary', 'primary'], ['Secondary', 'secondary'], ['Ghost', 'ghost'], ['Inverse', 'inverse']],
    (mod, st) => `<button class="h-btn h-btn--${mod} ${st === 'disabled' ? '' : st}"${st === 'disabled' ? ' disabled' : ''}>Button</button>`);
  matrix('#iconbtn-matrix', [['Primary', 'primary'], ['Neutral', 'neutral'], ['Ghost', 'ghost']],
    (mod, st) => `<button class="h-iconbtn h-iconbtn--${mod} ${st === 'disabled' ? '' : st}" aria-label="Send"${st === 'disabled' ? ' disabled' : ''}>${icon('arrow-up')}</button>`);

  // icons
  const used = ['search', 'sparkle', 'mic', 'arrow-up', 'arrow-right', 'arrow-left', 'arrow-right-left', 'chevron-down', 'chevron-up', 'chevron-left',
    'chevron-right', 'check', 'x', 'plus', 'minus', 'ellipsis', 'menu', 'list', 'map-pin', 'map', 'locate-fixed', 'bookmark', 'star', 'bell', 'user', 'users',
    'log-out', 'lock', 'shield', 'shield-alert', 'badge-check', 'briefcase-medical', 'building', 'calendar', 'calendar-days', 'calendar-clock', 'clock',
    'history', 'inbox', 'message-square', 'credit-card', 'settings', 'settings-2', 'file-text', 'file-pen-line', 'folder', 'image', 'upload', 'expand',
    'move-diagonal', 'square-chart-gantt', 'facebook', 'youtube', 'instagram', 'tiktok'];
  const grid = $('#icon-grid');
  for (const n of used) grid.append(el('button', { 'data-copy': n }, `${icon(n)}<span>${n}</span>`));
  const sgrid = $('#specialty-grid');
  for (const n of ['drop', 'clock', 'peaks', 'tooth', 'curve', 'vessel']) {
    sgrid.append(el('button', { 'data-copy': `specialty-${n}` }, `${icon('specialty-' + n)}<span>${n}</span>`));
  }

  // checklist: remembered per browser, harmless if storage is unavailable
  const KEY = 'hospital-ds-checks';
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch { saved = {}; }
  document.querySelectorAll('#checks input').forEach((box) => {
    box.checked = !!saved[box.dataset.k];
    box.addEventListener('change', () => {
      saved[box.dataset.k] = box.checked;
      try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch { /* keep the tick for this visit only */ }
    });
  });

  // lists of flagged items, built from the notes on the page
  const jump = (target, selector) => {
    const list = $(target);
    document.querySelectorAll(selector).forEach((n) => {
      const sec = n.closest('.ds-section');
      const title = n.querySelector('strong')?.textContent.replace(/\.$/, '') || '';
      list.append(el('li', {}, `<a href="#${sec.id}">${sec.querySelector('h2').textContent}</a><span>${title}</span>`));
    });
  };
  jump('#fix-list', '.note--fix');
  jump('#decide-list', '.note:not(.note--fix):not(.note--info)');

  // current section in the side nav
  const links = [...document.querySelectorAll('.ds-nav a')];
  const byId = Object.fromEntries(links.map((a) => [a.hash.slice(1), a]));
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      links.forEach((a) => a.classList.remove('is-current'));
      byId[e.target.id]?.classList.add('is-current');
    }
  }, { rootMargin: '-96px 0px -70% 0px' });
  document.querySelectorAll('.ds-section').forEach((s) => io.observe(s));
})();
