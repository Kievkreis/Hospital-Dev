# Hospital.com dev handoff

Static site with the coded parts of the Hospital.com design. Deployed on Vercel from `main`.

- `design-system.html`: tokens, logo, icons and components with their states. Generated, do not edit by hand.
- `gradient.html`: animated login gradient with controls and download.
- `illustrations.html`: placeholder.
- `assets/tokens.css`, `assets/components.css`: the files developers copy.

## Editing the design system page

Edit `tools/design-system.src.html`, then run:

    python3 tools/build_assets.py   # logo variants, favicon, Open Graph image (needs rsvg-convert)
    python3 tools/build_icons.py    # icon sprite and zip
    python3 tools/build_pages.py    # design-system.html, shared head and top bar
