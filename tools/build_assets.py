"""Derive logo variants, favicon and Open Graph image from the horizontal logo."""
import re, subprocess, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
logo = root / "assets/logo"
src = (logo / "hospital-logo-horizontal.svg").read_text()
word = re.search(r'<g id="wordmark">(.*?)</g>', src, re.S).group(1)
mark = re.search(r'<g id="mark">(.*?)</g>', src, re.S).group(1)
BLUE = "#2B5AF9"
def recolor(s, c): return re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{c}"', s)
def svg(w, h, body, vb=None): return f'<svg width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}" fill="none" xmlns="http://www.w3.org/2000/svg">\n{body}\n</svg>\n'
out = {}
out["hospital-logo-horizontal-black.svg"] = svg(1974, 420, recolor(word + mark, "#000000"))
out["hospital-logo-horizontal-white.svg"] = svg(1974, 420, recolor(word + mark, "#FFFFFF"))
out["hospital-mark.svg"] = svg(417, 420, mark)
out["hospital-mark-black.svg"] = svg(417, 420, recolor(mark, "#000000"))
out["hospital-mark-white.svg"] = svg(417, 420, recolor(mark, "#FFFFFF"))
# icon on blue square: same geometry as the Figma "icon-social-media-avatar-reversed" frame
out["hospital-icon-reversed.svg"] = svg(1920, 1920, f'<rect width="1920" height="1920" fill="{BLUE}"/>\n<g transform="translate(415.13 297.26) scale(2.9017)">{recolor(mark, "#FFFFFF")}</g>')
# vertical lockup on blue, wordmark centred under the mark
def vertical(w, h, mscale, wscale, top, gap, bg, mc, wc=None):
    mw, mh = 417 * mscale, 420 * mscale
    ww = (1974 - 516.56) * wscale
    mx = (w - mw) / 2
    wx = (w - ww) / 2 - 516.56 * wscale
    wy = top + mh + gap - 130.48 * wscale
    wm = recolor(word, wc) if wc else word
    return svg(w, h, f'<rect width="{w}" height="{h}" fill="{bg}"/>\n<g transform="translate({mx:.2f} {top}) scale({mscale})">{recolor(mark, mc)}</g>\n<g transform="translate({wx:.2f} {wy:.2f}) scale({wscale})">{wm}</g>')
out["hospital-logo-avatar-reversed.svg"] = vertical(1920, 1920, 1.3, 1.05, 480, 120, BLUE, "#FFFFFF", "#FFFFFF")
(root / "assets/og-image.svg").write_text(vertical(1200, 630, 0.5, 0.4, 130, 60, BLUE, "#FFFFFF", "#FFFFFF"))
(root / "favicon.svg").write_text(svg(64, 64, f'<rect width="64" height="64" rx="14" fill="{BLUE}"/>\n<g transform="translate(13.84 9.91) scale(0.09672)">{recolor(mark, "#FFFFFF")}</g>'))
for name, body in out.items(): (logo / name).write_text(body)
def png(svgp, pngp, w, h): subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), str(svgp), "-o", str(pngp)], check=True)
png(root / "assets/og-image.svg", root / "assets/og-image.png", 1200, 630)
png(logo / "hospital-icon-reversed.svg", root / "apple-touch-icon.png", 180, 180)
png(root / "favicon.svg", root / "favicon-32.png", 32, 32)
png(logo / "hospital-logo-horizontal.svg", logo / "hospital-logo-horizontal.png", 1974, 420)
png(logo / "hospital-icon-reversed.svg", logo / "hospital-icon-reversed.png", 1024, 1024)
png(logo / "hospital-logo-avatar-reversed.svg", logo / "hospital-logo-avatar-reversed.png", 1024, 1024)
print("ok", sorted(p.name for p in logo.iterdir()))
