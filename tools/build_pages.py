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
NAV = [("./", "Overview", "index"), ("gradient.html", "Gradient", "gradient"), ("design-system.html", "Design system", "design-system"), ("illustrations.html", "Illustrations", "illustrations"), ("open-items.html", "Open items", "open-items")]
def topbar(current):
    links = "\n".join(f'    <a href="{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>' for h, t, k in NAV)
    return f'''<header class="topbar">
  <a class="brand" href="./"><img src="assets/logo/hospital-logo-horizontal.svg" alt="Hospital.com" width="122" height="26"><span>Dev handoff</span></a>
  <nav aria-label="Sections">
{links}
  </nav>
  <a class="signout" href="/api/logout">Sign out</a>
</header>'''
icon = lambda m: f'<svg class="h-icon" aria-hidden="true"><use href="assets/icons/sprite.svg#{m.group(1)}"/></svg>'
src = (root / "tools/design-system.src.html").read_text()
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
for name in ("index", "gradient", "illustrations"):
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
print("built")
