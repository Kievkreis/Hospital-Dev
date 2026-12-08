"""Render design-system.html from its source and keep the shared head/topbar in sync on the other pages."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://hospital-dev-orpin.vercel.app"
HEAD = f'''<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#2B5AF9">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hospital.com">
<meta property="og:title" content="Hospital.com · Dev handoff">
<meta property="og:description" content="Design system, gradients and illustrations of the Hospital.com design, coded.">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">'''
NAV = [("./", "Overview", "index"), ("gradient.html", "Gradient", "gradient"), ("design-system.html", "Design system", "design-system"), ("illustrations.html", "Illustrations", "illustrations"), ("assets.html", "Assets", "assets"), ("open-items.html", "Open questions", "open-items")]
def topbar(current):
    links = "\n".join(f'    <a href="{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>' for h, t, k in NAV)
    return f'''<header class="topbar">
  <a class="brand" href="./"><img src="assets/logo/hospital-logo-horizontal.svg" alt="Hospital.com" width="122" height="26"><span>Dev handoff</span></a>
  <nav aria-label="Sections">
{links}
  </nav>
  <a class="signout" href="/api/logout">Sign out</a>
</header>'''
icon_html = lambda n: f'<svg class="h-icon" aria-hidden="true"><use href="assets/icons/sprite.svg#{n}"/></svg>'
icon = lambda m: f'<svg class="h-icon" aria-hidden="true"><use href="assets/icons/sprite.svg#{m.group(1)}"/></svg>'
src = (root / "tools/design-system.src.html").read_text()
import json as _json
_fl = _json.loads((root / "assets/flags/flags.json").read_text())
src = src.replace("{{flags}}", "".join(f'<figure><img src="assets/flags/{s}.png" alt="" width="36" height="24" loading="lazy"><figcaption>{n}</figcaption></figure>' for s, n in _fl))
src = src.replace("{{head}}", HEAD)
src = re.sub(r"\{\{topbar:([\w-]+)\}\}", lambda m: topbar(m.group(1)), src)
src = re.sub(r"\{\{i:([\w-]+)\}\}", icon, src)
(root / "design-system.html").write_text(src)

# open items page: the two lists are collected from the notes in the design system source
raw = (root / "tools/design-system.src.html").read_text()
found = {"fix": [], "decide": []}
for sec in re.finditer(r'<section class="ds-section" id="([\w-]+)">\s*<h2>(.*?)</h2>(.*?)</section>', raw, re.S):
    for note in re.finditer(r'<(?:p|div) class="(note[^"]*)">((?:(?!class="note[ "]).)*?)<strong>(.*?)</strong>', sec.group(3), re.S):
        if "note--info" in note.group(1): continue
        kind = "fix" if "note--fix" in note.group(1) else "decide"
        found[kind].append(f'<li><a href="design-system.html#{sec.group(1)}">{sec.group(2)}</a><span>{note.group(3).rstrip(".")}</span></li>')
op = (root / "tools/open-items.src.html").read_text().replace("{{head}}", HEAD)
op = re.sub(r"\{\{topbar:([\w-]+)\}\}", lambda m: topbar(m.group(1)), op)
op = op.replace("{{jump:fix}}", "\n".join(found["fix"])).replace("{{jump:decide}}", "\n".join(found["decide"]))
(root / "open-items.html").write_text(re.sub(r"\{\{i:([\w-]+)\}\}", icon, op))
for name in ("index", "gradient"):
    p = root / f"{name}.html"; s = p.read_text()
    s = re.sub(r'<header class="topbar">.*?</header>', lambda m: topbar(name), s, flags=re.S)
    s = re.sub(r'<link rel="icon".*?<meta name="twitter:card"[^>]*>\n', "", s, flags=re.S)
    s = s.replace('<link rel="stylesheet" href="assets/site.css">', HEAD + '\n<link rel="stylesheet" href="assets/site.css">', 1)
    p.write_text(s)
def inline_svg(m):
    raw = (root / f"assets/icons/{m.group(1)}.svg").read_text()
    body = re.search(r"<svg[^>]*>(.*)</svg>", re.sub(r"<!--.*?-->", "", raw, flags=re.S), re.S).group(1)
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{" ".join(body.split())}</svg>'
login = (root / "tools/login.src.html").read_text().replace("{{head}}", HEAD)
(root / "login.html").write_text(re.sub(r"\{\{svg:([\w-]+)\}\}", inline_svg, login))

# ---- Markdown export of the design system (draft, regenerated on every build)
import datetime, html
def text(x): return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\{\{i:[\w-]+\}\}", "", x))).strip()
md = ["# Hospital.com design system", "", f"Draft, generated {datetime.date.today():%d %b %Y} from the dev handoff site. The site is the reference; this file is a snapshot for tools and offline use.", ""]
css = (root / "assets/tokens.css").read_text()
md += ["## Tokens", ""]
for block in re.finditer(r"/\* ([^*]+?) \*/\n((?:\s*--[^\n]+\n)+)", css):
    md += [f"### {block.group(1).strip()}", "", "| Token | Value |", "|---|---|"]
    md += [f"| `--{k}` | `{v.strip()}` |" for k, v in re.findall(r"--([\w-]+):\s*([^;]+);", block.group(2))] + [""]
md += ["### Text styles (desktop)", "", "| Style | Font | Weight | Size / line height | Tracking |", "|---|---|---|---|---|"]
for name, weight, size, lh, fam, rest in re.findall(r"\.text-([\w-]+) \{ font: (\d+) (\d+)px/(\d+)px var\(--font-(\w+)\);([^}]*)\}", css):
    track = re.search(r"letter-spacing: ([^;]+)", rest)
    md.append(f"| {name} | {'Aspekta' if fam == 'sans' else 'Space Mono'} | {weight} | {size} / {lh} | {track.group(1) if track else '0'}{', uppercase' if 'uppercase' in rest else ''} |")
md += ["", "## Sections", ""]
for sec in re.finditer(r'<section class="ds-section" id="([\w-]+)">\s*<h2>(.*?)</h2>\s*<p>(.*?)</p>(.*?)</section>', raw, re.S):
    md += [f"### {text(sec.group(2))}", "", text(sec.group(3)), ""]
    specs = re.findall(r"<div><dt>(.*?)</dt><dd>(.*?)</dd></div>", sec.group(4), re.S)
    md += [f"- **{text(k)}:** {text(v)}" for k, v in specs if "Download" not in v] + ([""] if specs else [])
    for note in re.finditer(r'<(?:p|div) class="(note[^"]*)">((?:(?!class="note[ "]).)*?)<span class="note__tag">(.*?)</span><strong>(.*?)</strong>(.*?)</(?:span|p)>', sec.group(4), re.S):
        md += [f"> **{text(note.group(3))}: {text(note.group(4))}** {text(note.group(5))}", ""]
md += ["## Files", "", "- `assets/tokens.css`: all tokens as CSS custom properties", "- `assets/components.css`: component styles", "- Icons: Lucide, 1.5px stroke; pack in `assets/hospital-icons.zip`", "- Logos: `assets/hospital-logos.zip`", "- Fonts: `assets/hospital-fonts.zip` (Aspekta 250, 350, 400, 500; Space Mono 400)", ""]
(root / "assets/hospital-design-system.md").write_text("\n".join(md))

# ---- DESIGN.md: the full written handoff (rules + tokens + components with classes + open items)
dm = ["# Hospital.com DESIGN.md", "", f"Generated {datetime.date.today():%d %b %Y} from the dev handoff site (https://hospital-dev-orpin.vercel.app). If this file and the site disagree, the site wins.", "",
  "## How to use this", "",
  "- Build from `assets/tokens.css` and `assets/components.css`. Components use semantic tokens (`--color-*`), never the raw ramps.",
  "- Design widths: desktop 1440 (content 1200), tablet 1024 (content 944), phone 390 (content 350).",
  "- Spacing is on a 4px base. Cards: radius 20, 1px `--color-border-subtle`. Controls are fully rounded.",
  "- Type: Aspekta for everything; Space Mono only for short uppercase labels.",
  "- Every interactive part has default, hover, focus, pressed and disabled states on the site; copy them from there, including motion.",
  "- Icons: Lucide, 1.5px stroke. Sample places are in Toronto.", ""]
dm += md[4:md.index("## Sections")]
dm += ["## Components", ""]
for sec in re.finditer(r'<section class="ds-section" id="([\w-]+)">\s*<h2>(.*?)</h2>\s*<p>(.*?)</p>(.*?)</section>', raw, re.S):
    body = sec.group(4)
    dm += [f"### {text(sec.group(2))}", "", text(sec.group(3)), "", f"Live example: `design-system.html#{sec.group(1)}`", ""]
    classes = sorted(set(re.findall(r'class="[^"]*?\b((?:h|m)-[a-z]+(?:__[a-z]+)?(?:--[a-z-]+)?)', body)) | set(c for cl in re.findall(r'class="([^"]+)"', body) for c in cl.split() if re.match(r"^(h|m)-[a-z]", c)))
    if classes: dm += ["Classes: " + ", ".join(f"`.{c}`" for c in classes[:60]), ""]
    for h3 in re.findall(r"<h3[^>]*>(.*?)</h3>", body): dm.append(f"- Part: {text(h3)}")
    specs = re.findall(r"<div><dt>(.*?)</dt><dd>(.*?)</dd></div>", body, re.S)
    dm += [f"- **{text(k)}:** {text(v)}" for k, v in specs if "Download" not in v] + [""]
opsrc = (root / "tools/open-items.src.html").read_text()
dm += ["## Open questions for the client", ""] + [f"- {text(x)}" for x in re.findall(r"<label class=\"h-check\">(.*?)</label>", opsrc, re.S)] + [f"- {text(x)}" for x in re.findall(r"<li><a href=\"design-system.html#[^>]*>.*?</li>", opsrc, re.S)] + [""]
dm += md[md.index("## Files"):]
(root / "assets/DESIGN.md").write_text("\n".join(dm))

# ---- Assets page: galleries are built from whatever is in assets/photos/<group>/
GROUPS = [("patients", "Patients", "Licensed stock portraits of everyday people for patient cards, reviews and call-to-action sections."),
          ("doctors", "Doctors", "Licensed stock portraits of doctors for provider cards and profiles."),
          ("cities", "Cities and destinations", "Mexican city and coast photos for the Global care pages: Mexico City, Cancún, Puerto Vallarta, Guadalajara, Tulum and Baja California."),
          ("logos-insurers", "Insurer logos", "Example logos used in the design.")]
import zipfile
GROUP_NOTES = {
  "cities": '<p class="note">{{i:triangle-alert}}<span><span class="note__tag">To check</span><strong>Source and size.</strong> Photos 05 to 12 are licensed stock, not AI-generated, at full size (3000 px). Photos 01 to 04 are taken from the Figma file as they are: Cancún is 2400 px wide, the other three are 626 px previews, and their stock licence is not confirmed, so replace them or find the originals before launch.</span></p>',
  "logos-insurers": '<p class="note note--fix">{{i:triangle-alert}}<span><span class="note__tag">From the client</span><strong>Placeholder logos.</strong> These logos were copied from zocdoc.com as examples. The client needs to send the real insurer list, the official logo files and confirm permission to show them.</span></p>'}
parts, everything = [], []
for key, title, lead in GROUPS:
    base = "assets" if key.startswith("logos") else "assets/photos"
    files = sorted(f for f in (root / base / key).iterdir() if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))
    if not key.startswith('logos'): everything += [(key, f) for f in files]
    if files:
        files = [f for f in files if not f.name.startswith('hospital-')]
        with zipfile.ZipFile(root / f"{base}/hospital-{key}.zip", "w", zipfile.ZIP_STORED) as z:
            for f in files: z.write(f, f"{key}/{f.name}")
        cells = "".join(f'<figure><a href="{base}/{key}/{f.name}" download><img src="{(base + "/thumbs") if base.endswith("photos") else base}/{key}/{f.name}" alt="" loading="lazy"></a><figcaption>{f.stem.replace("-", " ")}</figcaption></figure>' for f in files)
        head = f'<div class="ds-section__head"><div><h2>{title}</h2><p>{lead} {len(files)} photos.</p></div><a class="h-btn h-btn--secondary" href="{base}/hospital-{key}.zip" download>{icon_html("download")}Download {title.lower()}</a></div>'
        body = f'<div class="demo"><div class="gallery{" gallery--logos" if key.startswith("logos") else ""}">{cells}</div></div>'
        body += GROUP_NOTES.get(key, '')
    else:
        head = f'<h2>{title}</h2><p>{lead}</p>'
        body = '<div class="demo empty"><p><b>No files here yet.</b> Photos placed in <code>assets/photos/' + key + '/</code> appear on this page after the next build.</p></div>'
    parts.append(f'<section class="ds-section" id="{key}">{head}{body}</section>')
all_btn = ""
if everything:
    with zipfile.ZipFile(root / "assets/photos/hospital-photos.zip", "w", zipfile.ZIP_STORED) as z:
        for key, f in everything: z.write(f, f"{key}/{f.name}")
    all_btn = f'<p style="margin-top:24px"><a class="h-btn h-btn--primary" href="assets/photos/hospital-photos.zip" download>{icon_html("download")}Download all ({len(everything)} photos)</a></p>'
ap = (root / "tools/assets.src.html").read_text().replace("{{head}}", HEAD).replace("{{groups}}", "\n".join(parts)).replace("{{download_all}}", all_btn)
ap = re.sub(r"\{\{topbar:([\w-]+)\}\}", lambda m: topbar(m.group(1)), ap)
(root / "assets.html").write_text(re.sub(r"\{\{i:([\w-]+)\}\}", icon, ap))

# ---- Illustrations page
import importlib.util
_s = importlib.util.spec_from_file_location("bi", root / "tools/build_illus.py"); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
ILL_CSS = (root / "assets/illus.css").read_text()
STANDALONE_CSS = re.sub(r"figure:hover (\.(?:ill--\w+|cyc\d?))", r"\1:hover", ILL_CSS).replace(".cyc:hover:has(.it:hover)", ".cyc:has(.it:hover)").replace(".cyc:hover .it:hover", ".cyc .it:hover")
(root / "assets/illustrations/code").mkdir(exist_ok=True)
def gal(folder):
    fs = sorted((root / folder).glob("*.png")); cells = ""
    for f in fs:
        live = _m.out.get(f.stem); title = f.stem.replace("-", " ").capitalize()
        if live:
            (root / f"assets/illustrations/code/{f.stem}.svg").write_text(live.replace("<defs>", "<style>" + STANDALONE_CSS + "</style><defs>", 1))
            btn = f'<span><button type="button" data-copy-file="assets/illustrations/code/{f.stem}.svg">Copy code</button><a href="assets/illustrations/code/{f.stem}.svg" download>Download SVG</a></span>'
            cells += f'<figure tabindex="0">{live}<figcaption><span>{title}</span>{btn}</figcaption></figure>'
        else:
            cells += f'<figure><img src="{folder}/{f.name}" alt="{title}" loading="lazy" width="800" height="600"><figcaption><span>{title} · still image</span></figcaption></figure>'
    return cells, fs
ok, okf = gal("assets/illustrations"); rv, rvf = gal("assets/illustrations/review")
with zipfile.ZipFile(root / "assets/illustrations/hospital-illustrations.zip", "w", zipfile.ZIP_STORED) as z:
    for f in sorted((root / "assets/illustrations/code").glob("*.svg")): z.write(f, f"illustrations/{f.name}")
    z.write(root / "assets/illus.css", "illustrations/illus.css")
# ---- Window illustrations (looped video behind a frame)
WINS = [("window-world-of-care", "A world of care", "Explore beyond borders", "3.42h", "Montreal", "41.39° N / 2.17° E", "sky", .46),
        ("window-smile-worth-the-trip", "A smile worth the trip", "Verified dental clinics abroad", "Verified", "Dental clinic", "21.16° N / 86.85° W", "bottom", 1),
        ("window-close-to-home", "Close to home", "Care a short flight away", "2.30h", "Cancún", "21.16° N / 86.85° W", "top", .3),
        ("window-implants-in-mexico", "Implants in Mexico", "From $790, with crown", "4.15h", "Puerto Vallarta", "20.65° N / 105.23° W", "top", .62)]
WIN_CSS = re.search(r"/\* win:start \*/(.*?)/\* win:end \*/", ILL_CSS, re.S).group(1).strip()
SCRIM = {"sky": '<stop offset="0" stop-color="#1f47b8" stop-opacity=".25"/><stop offset=".5" stop-color="#1f47b8" stop-opacity="0"/>', "top": '<stop offset="0" stop-color="#2452c4" stop-opacity=".96"/><stop offset=".4" stop-color="#3a6bd6" stop-opacity=".8"/><stop offset=".66" stop-color="#5f87ff" stop-opacity="0"/>', "bottom": '<stop offset="0" stop-color="#16294a" stop-opacity=".5"/><stop offset=".3" stop-color="#16294a" stop-opacity="0"/><stop offset=".58" stop-color="#16294a" stop-opacity="0"/><stop offset="1" stop-color="#16294a" stop-opacity=".82"/>'}
ARC = "M35 139A130.300 130.300 0 0 1 287 139"
wn = ""; wdir = root / "assets/illustrations/windows"
for slug, title, sub, val, place, coord, pos, prog in WINS:
    ty = 372 if pos == "bottom" else 131
    core = (f'<div class="win win--{pos}">\n  <video src="{{base}}{slug}.webm" poster="{{base}}{slug}.jpg" autoplay loop muted playsinline aria-hidden="true"></video>\n'
            f'  <svg class="win__ui" style="--p:{prog}" viewBox="0 0 322 463" role="img" aria-label="{title}. {sub}. {val}, {place}">\n'
            f'    <defs><linearGradient id="sc-{slug}" x1="0" y1="0" x2="0" y2="1">{SCRIM[pos]}</linearGradient></defs><rect width="322" height="463" fill="url(#sc-{slug})"/>\n'
            f'    <path d="{ARC}" fill="none" stroke="#fff" stroke-opacity=".14" stroke-width="6" stroke-linecap="round"/>\n'
            f'    <path class="win__arc" d="{ARC}" pathLength="1" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="7" stroke-linecap="round"/><circle class="win__head" r="5.500" fill="#fff"/>\n'
            f'    <text x="161" y="72" font-size="13.300" fill="#e7f2ff">{val}</text><text x="161" y="89" font-size="13.300" fill="#e7f2ff" fill-opacity=".6">{place}</text>\n'
            f'    <text x="161" y="{ty}" font-size="23.200" font-weight="500" fill="#fff">{title}</text><text x="161" y="{ty+25}" font-size="14.100" fill="#e7f2ff">{sub}</text>\n  </svg>\n'
            f'  <img class="win__frame" src="{{base}}window-frame.png" alt="" width="610" height="848">\n'
            f'  <p class="win__coord">{coord}</p>\n</div>')
    (wdir / f"{slug}.html").write_text("<style>\n" + WIN_CSS + "\n</style>\n" + core.replace("{base}", "") + "\n")
    btn = f'<span><button type="button" data-copy-file="assets/illustrations/windows/{slug}.html">Copy code</button><a href="assets/illustrations/windows/{slug}.webm" download>WebM</a></span>'
    wn += f'<figure>{core.replace("{base}", "assets/illustrations/windows/")}<figcaption><span>{title}</span>{btn}</figcaption></figure>'
with zipfile.ZipFile(root / "assets/illustrations/hospital-windows.zip", "w", zipfile.ZIP_STORED) as z:
    for f in sorted(wdir.iterdir()): z.write(f, f"windows/{f.name}")
il = (root / "tools/illustrations.src.html").read_text().replace("{{windows}}", wn).replace("{{head}}", HEAD).replace("{{approved}}", ok).replace("{{review}}", rv)
il = re.sub(r"\{\{topbar:([\w-]+)\}\}", lambda m: topbar(m.group(1)), il)
(root / "illustrations.html").write_text(re.sub(r"\{\{i:([\w-]+)\}\}", icon, il))
print("built")
