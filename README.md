# SINEXT

Static site for SINEXT: independent guides to AI and marketing tools for agencies and SMBs.

- Page content lives in `build.py`; the stylesheet and logo live in `assets/`.
- Run `python3 build.py` to regenerate `public/`, then commit `public/` too.
- Hosted on Render as a static site with publish directory `public` (no build step on Render).
- The HTML/CSS/SVG files at the repo root are a flattened upload and aren't published; they can be removed.
