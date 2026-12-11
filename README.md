# SINEXT

Static site for SINEXT: independent guides to AI and marketing tools for agencies and SMBs.

- Guides live in `content/guides/` (one file each: a metadata comment, then the HTML body). Tools and affiliate links live in `content/tools.json`. Page templates and the About, Disclosure and Privacy pages live in `build.py`; the stylesheet and logo live in `assets/`.
- `AUTOPILOT.md` is the brief and queue for the weekly scheduled session that writes and refreshes guides.
- Run `python3 build.py` to regenerate `public/`, then commit `public/` too.
- Hosted on Render as a static site with publish directory `public` (no build step on Render).

## Switching things on
- **Affiliate links:** in `content/tools.json`, paste the tracking link into that tool's `"aff"` once the programme has approved you. Every mention in the guides then uses it, labelled "(affiliate link)" with `rel="sponsored nofollow"`.
- **Newsletter:** `BEEHIIV_FORM_ID` holds the beehiiv subscribe form id (from its embed code). The home page shows the form and the Privacy page switches to the beehiiv wording.
- **Contact email:** set `CONTACT_EMAIL`.
Then run `python3 build.py` and commit.
