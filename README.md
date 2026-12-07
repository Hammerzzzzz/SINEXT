# SINEXT

Static site for SINEXT: independent guides to AI and marketing tools for agencies and SMBs.

- Page content lives in `build.py`; the stylesheet and logo live in `assets/`.
- Run `python3 build.py` to regenerate `public/`, then commit `public/` too.
- Hosted on Render as a static site with publish directory `public` (no build step on Render).

## Switching things on
- **Affiliate links:** in `build.py`, find `TOOLS` and paste the tracking link into that tool's `"aff"` once the programme has approved you. Every mention in the guides then uses it, labelled "(affiliate link)" with `rel="sponsored nofollow"`.
- **Newsletter:** `BEEHIIV_FORM_ID` holds the beehiiv subscribe form id (from its embed code). The home page shows the form and the Privacy page switches to the beehiiv wording.
- **Contact email:** set `CONTACT_EMAIL`.
Then run `python3 build.py` and commit.
