"""Generates the SINEXT static site into ./public. Run: python3 build.py"""
from pathlib import Path
import re
import datetime
import shutil

SITE = "SINEXT"
TAGLINE = "The AI-powered marketing stack for agencies and SMBs"
BASE_URL = "https://sinext.onrender.com"  # change when the custom domain is live
OUT = Path(__file__).parent / "public"
UPDATED = "7 December 2026"
# Newsletter: the data-beehiiv-form id from beehiiv's subscribe form embed code (Grow > Subscribe forms).
BEEHIIV_FORM_ID = "fc217d9d-3b64-4115-b9df-4ed6f5a5f067"
BEEHIIV_EMBED_SRC = BEEHIIV_FORM_ID  # kept so older checks still work

# Tools mentioned in guides. "site" is the vendor's official page. Put a tracking link in "aff" ONLY once the programme
# has approved you (Status "Approved" in the tracker); the link is then labelled and marked rel="sponsored nofollow".
import json
CONTENT = Path(__file__).parent / "content"
TOOLS = json.loads((CONTENT / "tools.json").read_text(encoding="utf-8"))

CONTACT_EMAIL = ""  # TODO (Nigel): add the contact email here; About and Privacy pick it up automatically.

NAV = [("index.html", "Home"), ("guides/index.html", "Guides"), ("about.html", "About"), ("disclosure.html", "Disclosure")]


def tool_link(key, text=None):
    t = TOOLS[key]
    text = text or t["name"]
    if t["aff"]:
        return f'<a href="{t["aff"]}" rel="sponsored nofollow noopener" target="_blank">{text}</a><span class="aff-label"> (affiliate link)</span>'
    return f'<a href="{t["site"]}" rel="noopener" target="_blank">{text}</a>'


def link_tools(html):
    """Replace [[key]] or [[key|link text]] with a link to the tool."""
    return re.sub(r"\[\[(\w+)(?:\|([^\]]+))?\]\]", lambda m: tool_link(m.group(1), m.group(2)), html)


def tools_box(keys):
    links = "".join(f"<li>{tool_link(k)}</li>" for k in keys)
    return f'<div class="tools-box"><h2>Check current plans and prices</h2><p>Prices and limits change often. Go to each vendor\'s own page before you buy.</p><ul>{links}</ul></div>'


def newsletter_html(heading_tag="h2"):
    if BEEHIIV_EMBED_SRC:
        form = (f'<div class="beehiiv-embed"><script async src="https://subscribe-forms.beehiiv.com/v3/loader.js" '
                f'data-beehiiv-form="{BEEHIIV_FORM_ID}"></script></div>')
        lead = "One email a week: the tools worth your time, the ones that aren't, and the workflows that save agencies hours."
        title = "The SINEXT newsletter."
    else:
        form = ""
        lead = "One email a week: the tools worth your time, the ones that aren't, and the workflows that save agencies hours."
        title = "The SINEXT newsletter.<br>Coming soon."
    return f'<div class="panel" id="newsletter"><{heading_tag}>{title}</{heading_tag}><p>{lead}</p>{form}</div>'


def contact_html():
    if CONTACT_EMAIL:
        return f'Email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.'
    return "A contact email address is coming soon."


def page(path, title, description, body, depth=0):
    root = "../" * depth
    nav = "".join(
        f'<a href="{root}{href}"{" class=\"home-link\"" if label == "Home" else ""}{" aria-current=\"page\"" if href == path else ""}>{label}</a>'
        for href, label in NAV
    )
    full_title = f"{title} | {SITE}" if title != SITE else f"{SITE}: {TAGLINE}"
    html = f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{BASE_URL}/{path.replace('index.html', '')}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<link rel="icon" href="{root}assets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<link rel="stylesheet" href="{root}assets/style.css">
</head>
<body>
<header class="site-header"><div class="wrap">
  <a class="logo" href="{root}index.html" aria-label="SINEXT home"><b>SI<span>NEXT</span></b></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="wrap">
  <div>&copy; {datetime.date.today().year} {SITE}. Independent guides to AI and marketing tools.<br>
  Some links may be affiliate links. <a href="{root}disclosure.html">How we make money</a>.</div>
  <nav aria-label="Footer"><a href="{root}about.html">About</a><a href="{root}disclosure.html">Affiliate disclosure</a><a href="{root}privacy.html">Privacy</a></nav>
</div></footer>
</body>
</html>
"""
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")


NEWSLETTER_PRIVACY_SOON = """<p>When newsletter sign-up opens, we'll update this policy to explain which provider stores your email address, how it's used and how to unsubscribe.</p>"""
NEWSLETTER_PRIVACY_LIVE = """<p>If you subscribe to the SINEXT newsletter, your email address is stored by our newsletter provider, beehiiv, and used only to send
you the newsletter. The sign-up form is loaded from beehiiv's servers. Every email has an unsubscribe link, and you can unsubscribe at any time.
beehiiv's own privacy policy applies to the data it processes for us.</p>"""

GUIDE_NOTICE = """<div class="notice"><strong>How this guide was made:</strong> compiled from each vendor's published
features and terms. Hands-on test notes are being added tool by tool, and the page shows the date of each update.
Some links may become affiliate links; that never changes what we recommend. <a href="../disclosure.html">Read our disclosure</a>.</div>"""

def _fmt(d):
    return datetime.date.fromisoformat(d).strftime("%-d %B %Y")


def load_guides():
    """Each guide is one file in content/guides/: a metadata comment block, then the HTML body.
    Add a guide by adding a file; newest published first on the site."""
    guides = []
    for f in sorted((CONTENT / "guides").glob("*.html")):
        text = f.read_text(encoding="utf-8")
        m = re.match(r"<!--\n(.*?)\n-->\n", text, re.S)
        meta = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
        meta["tools"] = [t.strip() for t in meta.get("tools", "").split(",") if t.strip()]
        unknown = [t for t in meta["tools"] if t not in TOOLS] + [k for k in re.findall(r"\[\[(\w+)", text) if k not in TOOLS]
        if unknown:
            raise SystemExit(f"{f.name}: tool keys missing from content/tools.json: {sorted(set(unknown))}")
        meta["body"] = text[m.end():]
        guides.append(meta)
    guides.sort(key=lambda g: (g["published"], g["slug"]), reverse=True)
    return guides


GUIDES = load_guides()


def build():
    # Home
    cards = "".join(
        f"""<div class="card"><span class="tag">{g['tag']}</span>
<h3><a href="guides/{g['slug']}">{g['title']}</a></h3><p>{g['summary']}</p>
<a class="more" href="guides/{g['slug']}">Read the guide</a></div>"""
        for g in GUIDES
    )
    page(
        "index.html",
        SITE,
        "Independent guides to the AI and marketing tools agencies and small businesses run on: email, social media, SEO, automation and AI content.",
        f"""
<div class="wrap">
<section class="hero">
  <p class="eyebrow">Independent tool guides</p>
  <h1>{TAGLINE}.</h1>
  <p class="lede">Plain-English guides to the email, social media, SEO, automation and AI tools that agencies and small businesses actually run on. No hype, and clear about how we're paid.</p>
  <div class="actions"><a class="btn" href="guides/index.html">Browse the guides</a><a class="link-more" href="about.html">How we review</a></div>
</section>
</div>
<div class="band"><div class="wrap">
  <div class="section-head"><h2>Latest guides.</h2><p>Organised around the job you need done, not a ranking.</p></div>
  <div class="grid">{cards}</div>
</div></div>
<div class="wrap">
<section>
  <div class="section-head"><h2>What we cover.</h2><p>The tools agencies and small businesses rely on every day.</p></div>
  <div class="cats"><span>Email &amp; newsletters</span><span>Social media management</span><span>SEO</span><span>Automation</span><span>AI content</span><span>Sales outreach</span></div>
</section>
</div>
<div class="band"><div class="wrap">
  {newsletter_html()}
</div></div>
""",
    )

    # Guides index
    page(
        "guides/index.html",
        "Guides",
        "Comparisons and buying guides for AI and marketing tools for agencies and SMBs.",
        f"""<div class="wrap"><section class="hero"><p class="eyebrow">Guides</p><h1>Tool guides and comparisons</h1>
<p class="lede">Each guide is organised around the job you need done, not a ranking. Pages show the date they were last updated.</p></section>
</div><div class="band"><div class="wrap"><div class="grid">{cards.replace('href="guides/', 'href="')}</div></div></div>""",
        depth=1,
    )

    # Guide pages
    for g in GUIDES:
        page(
            f"guides/{g['slug']}",
            g["title"],
            g["summary"],
            f"""<div class="wrap narrow"><article>
<span class="tag">{g['tag']}</span>
<h1>{g['title']}</h1>
<p class="meta">Last updated {_fmt(g['updated'])}</p>
{GUIDE_NOTICE}
{link_tools(g['body'])}
{tools_box(g['tools'])}
</article></div>""",
            depth=1,
        )

    # About
    page(
        "about.html",
        "About",
        "Who runs SINEXT and how we review AI and marketing tools.",
        """<div class="wrap narrow"><article>
<p class="eyebrow">About</p>
<h1>About SINEXT</h1>
<p>SINEXT is an independent guide to the AI and marketing tools that agencies and small businesses depend on: email and newsletter
platforms, social media management, SEO, automation and AI content tools.</p>
<p>SINEXT is run by Nigel Hammersley, an international digital and communications executive. Nigel was most recently
Chief Digital Officer, Middle East at Edelman, leading digital strategy, innovation and integrated communications, and has spent
recent years focused on how AI is reshaping business models, creative production and the way teams work.</p>
<p>Nigel is a longstanding member of the International Academy of Digital Arts and Sciences, judging the Webby and Lovie Awards,
and serves on the boards of Stardust Me and the New Zealand Business Council in the UAE. SINEXT puts that experience to a practical
question: which tools genuinely earn their place in an agency or small-business stack.</p>

<h2>Why it exists</h2>
<p>Most software reviews are written to rank, not to help you choose. Agencies and small businesses have specific needs, such as client
workspaces, approvals, reporting and costs that grow with every client, and generic "top 10" lists rarely address them. SINEXT organises
every guide around the job you need done.</p>

<h2>How we review</h2>
<ol class="steps">
<li><strong>Start with the job.</strong> Each guide begins with the problem an agency or SMB is trying to solve.</li>
<li><strong>Check the facts at the source.</strong> Features, plans and terms come from vendors' own pages, and every page shows when it was last updated.</li>
<li><strong>Test before we recommend.</strong> Hands-on notes are added as each tool is tested. Where a guide is based on research rather than testing, it says so.</li>
<li><strong>Keep money out of the verdict.</strong> We may earn a commission from some links. Tools that pay us nothing are covered the same way, and we'll recommend them when they're the better fit.</li>
</ol>

<h2>Get in touch</h2>
<p>""" + contact_html() + """</p>
</article></div>""",
    )

    # Disclosure
    page(
        "disclosure.html",
        "Affiliate disclosure",
        "How SINEXT makes money and how that affects (and doesn't affect) our recommendations.",
        f"""<div class="wrap narrow"><article>
<p class="eyebrow">Disclosure</p>
<h1>Affiliate disclosure</h1>
<p class="meta">Last updated {UPDATED}</p>
<p>SINEXT is free to read. To keep it that way, some links on this site are affiliate links. If you click one and buy, we may earn a commission
from the vendor. This costs you nothing extra, and sometimes the vendor gives you a discount for using our link.</p>
<h2>What this means for you</h2>
<ul class="checklist">
<li>Affiliate links are clearly labelled near where they appear, and each guide includes a disclosure at the top.</li>
<li>Commissions never decide what we recommend. We cover tools that pay us nothing in the same way as tools that do.</li>
<li>No vendor can pay for a better rating or review placement. If we ever publish sponsored content, it will be labelled as an advert.</li>
<li>Commission rates and terms change; we don't let a higher rate change a verdict.</li>
</ul>
<h2>Who we work with</h2>
<p>We may join affiliate programmes run directly by software vendors or through affiliate networks such as PartnerStack, Impact, FirstPromoter and Awin.</p>
<p>This disclosure is written to meet UK advertising rules (the CAP Code) and the US FTC's guidance on endorsements.</p>
</article></div>""",
    )

    # Privacy
    page(
        "privacy.html",
        "Privacy policy",
        "How SINEXT handles personal data.",
        f"""<div class="wrap narrow"><article>
<p class="eyebrow">Privacy</p>
<h1>Privacy policy</h1>
<p class="meta">Last updated {UPDATED}</p>
<h2>What we collect</h2>
<p>This site does not currently use analytics, advertising cookies or tracking pixels. The only personal information we ask for is your email address, if you choose to subscribe to the newsletter.
Our hosting provider (Render) processes standard server logs, such as IP addresses and browser type, to deliver and secure the site.</p>
<h2>Affiliate links</h2>
<p>When you click an affiliate link, the vendor or affiliate network may set a cookie on their own site to record that you came from SINEXT.
Their privacy policies apply to that data.</p>
<h2>Newsletter</h2>
""" + (NEWSLETTER_PRIVACY_LIVE if BEEHIIV_EMBED_SRC else NEWSLETTER_PRIVACY_SOON) + """
<h2>Your rights</h2>
<p>Under UK GDPR you can ask what personal data we hold about you and ask us to correct or delete it. """ + contact_html() + """</p>
</article></div>""",
    )

    # 404, robots, sitemap
    page(
        "404.html",
        "Page not found",
        "Page not found.",
        """<div class="wrap narrow"><article><h1>Page not found</h1><p>That page doesn't exist. Try the <a href="/guides/">guides</a> or the <a href="/">home page</a>.</p></article></div>""",
    )
    # Static assets (edit them in ./assets, not in ./public)
    shutil.copytree(Path(__file__).parent / "assets", OUT / "assets", dirs_exist_ok=True)
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")
    lastmod = {f"guides/{g['slug']}": f"<lastmod>{g['updated']}</lastmod>" for g in GUIDES}
    urls = ["", "guides/", "about.html", "disclosure.html", "privacy.html"] + [f"guides/{g['slug']}" for g in GUIDES]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{BASE_URL}/{u}</loc>{lastmod.get(u, '')}</url>\n" for u in urls)
        + "</urlset>\n"
    )


if __name__ == "__main__":
    build()
    print("Built into", OUT)
