"""Write custom icons, then build the SVG sprite and the downloadable zip."""
import pathlib, re, zipfile
root = pathlib.Path(__file__).resolve().parent.parent
icons, spec = root / "assets/icons", root / "assets/icons-specialty"
def stroke(body, size=40): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n  {body}\n</svg>\n'
SPECIALTY = {
 "drop": '<path d="M15.5 2C8.75 11 2 17.75 2 24.5C2 28.0804 3.42232 31.5142 5.95406 34.0459C8.4858 36.5777 11.9196 38 15.5 38C19.0804 38 22.5142 36.5777 25.0459 34.0459C27.5777 31.5142 29 28.0804 29 24.5C29 17.75 22.25 11 15.5 2Z"/>',
 "clock": '<path d="M38 20C38 29.9411 29.9411 38 20 38C10.0589 38 2 29.9411 2 20C2 10.0589 10.0589 2 20 2C29.9411 2 38 10.0589 38 20Z"/><path d="M20 8V20L29 26"/>',
 "peaks": '<path d="M2 33.5L14 6.5L20 21.5L26 6.5L38 33.5"/>',
 "tooth": '<path d="M9.71429 2C4.57143 2 2 7.14286 2 14.8571C2 27.7143 7.14286 38 12.2857 38C16.1429 38 16.1429 30.2857 20 30.2857C23.8571 30.2857 23.8571 38 27.7143 38C32.8571 38 38 27.7143 38 14.8571C38 7.14286 35.4286 2 30.2857 2C26.4286 2 25.1429 4.57143 20 4.57143C14.8571 4.57143 13.5714 2 9.71429 2Z"/>',
 "curve": '<path d="M12.8571 2C7.71429 9.71429 7.71429 14.8571 12.8571 20C18 25.1429 18 30.2857 12.8571 38"/>',
 "vessel": '<path d="M8.79976 2H31.1998L28.3998 15.8462L33.9998 24.1538C33.9998 27.8261 32.5248 31.3479 29.8993 33.9446C27.2737 36.5412 23.7128 38 19.9998 38C16.2867 38 12.7258 36.5412 10.1003 33.9446C7.47475 31.3479 5.99976 27.8261 5.99976 24.1538L11.5998 15.8462L8.79976 2Z"/>',
}
for n, b in SPECIALTY.items(): (spec / f"{n}.svg").write_text(stroke(b))
TIKTOK = "M14.7246 1.25V2.75H12.96L12.9551 15.7773C12.9551 15.7863 12.9554 15.7957 12.9551 15.8047C12.8849 17.7468 11.2848 19.3094 9.32422 19.3096C8.10352 19.3096 7.0353 18.7031 6.375 17.7988L6.98047 17.3564L7.37695 17.0674L6.37793 17.792C5.946 17.1961 5.68848 16.4626 5.68848 15.666C5.68852 13.747 7.17909 12.1706 9.06445 12.0371V10.1055C9.02268 10.1079 8.98143 10.1113 8.94629 10.1133C8.92784 10.1143 8.90247 10.1151 8.87695 10.1162C6.01482 10.3381 3.75 12.7428 3.75 15.6709C3.75005 17.1347 4.3165 18.4682 5.24609 19.4688C6.26665 20.5639 7.71922 21.25 9.32422 21.25C12.3939 21.2498 14.8974 18.7487 14.8975 15.6709V8.68164C14.8976 8.40056 15.0556 8.14298 15.3057 8.01465C15.5558 7.88642 15.8566 7.90929 16.085 8.07324C17.1165 8.81373 18.3457 9.29618 19.6768 9.42969V7.47949C19.5377 7.46034 19.3998 7.43859 19.2646 7.40918C18.0692 7.15485 17.0252 6.50818 16.2568 5.62695C15.5645 4.83315 15.0965 3.84153 14.9482 2.75H14.7295V1.25H15.6484C16.0624 1.25026 16.3984 1.58595 16.3984 2C16.3984 3.01048 16.7686 3.93292 17.3867 4.6416C17.8828 5.21052 18.5297 5.63948 19.2617 5.86035L19.5801 5.94238L19.584 5.94336C19.8519 6.00167 20.1326 6.0332 20.4268 6.0332C20.8409 6.03326 21.1768 6.36902 21.1768 6.7832V10.2188C21.1768 10.6329 20.8409 10.9687 20.4268 10.9688C18.9789 10.9688 17.609 10.6227 16.3975 10.0107V15.6709C16.3974 19.5767 13.2228 22.7498 9.32422 22.75C7.28243 22.75 5.43941 21.8756 4.14941 20.4912L4.14844 20.4902C2.97249 19.225 2.25005 17.5311 2.25 15.6709C2.25 11.8766 5.24549 8.77395 8.99316 8.60742C9.00302 8.60684 9.0134 8.60704 9.02344 8.60645C9.0806 8.60306 9.14022 8.59934 9.18848 8.59668C9.22407 8.59472 9.2855 8.5918 9.32422 8.5918C9.39293 8.5918 9.43895 8.59118 9.47852 8.59082C9.5152 8.59049 9.55918 8.58978 9.60645 8.5918C9.70046 8.59581 9.79343 8.60888 9.91406 8.625C10.2864 8.6749 10.5645 8.99341 10.5645 9.36914V12.8447C10.5644 13.083 10.4507 13.3069 10.2588 13.4482C10.0669 13.5895 9.81938 13.6312 9.5918 13.5605C9.505 13.5336 9.4604 13.5287 9.44336 13.5273C9.43362 13.5266 9.42355 13.5262 9.40918 13.5264C9.40076 13.5265 9.39221 13.527 9.37793 13.5273C9.36564 13.5276 9.34549 13.5273 9.32422 13.5273C8.1476 13.5273 7.18852 14.487 7.18848 15.666C7.18848 16.1325 7.33821 16.5599 7.59277 16.9111L7.58691 16.9141C7.98446 17.4585 8.61483 17.8096 9.32422 17.8096C10.4684 17.8094 11.4086 16.8969 11.4551 15.7607L11.46 2C11.4601 1.58588 11.7958 1.25 12.21 1.25H14.7246Z"
(icons / "tiktok.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="currentColor" stroke="none">\n  <path d="{TIKTOK}"/>\n</svg>\n')
symbols = []
for d, prefix in ((icons, ""), (spec, "specialty-")):
    for f in sorted(d.glob("*.svg")):
        if f.name == "sprite.svg": continue
        s = f.read_text()
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        inner = re.sub(r"<!--.*?-->", "", s, flags=re.S)
        inner = re.search(r"<svg[^>]*>(.*)</svg>", inner, re.S).group(1).strip()
        extra = ' fill="currentColor" stroke="none"' if f.stem == "tiktok" else ""
        symbols.append(f'<symbol id="{prefix}{f.stem}" viewBox="{vb}"{extra}>{" ".join(inner.split())}</symbol>')
(icons / "sprite.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" style="display:none">\n' + "\n".join(symbols) + "\n</svg>\n")
with zipfile.ZipFile(root / "assets/hospital-icons.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(icons.glob("*.svg")):
        if f.name != "sprite.svg": z.write(f, f"icons/{f.name}")
    for f in sorted(spec.glob("*.svg")): z.write(f, f"icons-specialty/{f.name}")
with zipfile.ZipFile(root / "assets/hospital-logos.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted((root / "assets/logo").iterdir()): z.write(f, f"logo/{f.name}")
with zipfile.ZipFile(root / "assets/hospital-fonts.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted((root / "assets/fonts").iterdir()): z.write(f, f"fonts/{f.name}")
print(len(symbols), "symbols;", ", ".join(sorted(f.stem for f in icons.glob("*.svg") if f.stem != "sprite")))
