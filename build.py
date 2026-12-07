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
TOOLS = {
    "beehiiv": {"name": "beehiiv", "site": "https://www.beehiiv.com/pricing", "aff": "https://www.beehiiv.com/?via=nigel-hammersley"},
    "kit": {"name": "Kit", "site": "https://kit.com/pricing", "aff": ""},
    "mailerlite": {"name": "MailerLite", "site": "https://www.mailerlite.com/pricing", "aff": ""},
    "getresponse": {"name": "GetResponse", "site": "https://www.getresponse.com/pricing", "aff": ""},
    "aweber": {"name": "AWeber", "site": "https://www.aweber.com/pricing.htm", "aff": ""},
    "systeme": {"name": "Systeme.io", "site": "https://systeme.io/pricing", "aff": "https://hammers-hammersley.systeme.io/proxy/request/620768c1f78b9e3d77a4d6ac040ed44939fe7"},
    "publer": {"name": "Publer", "site": "https://publer.com/plans", "aff": ""},
    "socialpilot": {"name": "SocialPilot", "site": "https://www.socialpilot.co/plans", "aff": ""},
    "socialbee": {"name": "SocialBee", "site": "https://socialbee.com/pricing/", "aff": ""},
    "vistasocial": {"name": "Vista Social", "site": "https://vistasocial.com/pricing/", "aff": ""},
    "metricool": {"name": "Metricool", "site": "https://metricool.com/pricing/", "aff": ""},
    "make": {"name": "Make", "site": "https://www.make.com/en/pricing", "aff": ""},
    "zapier": {"name": "Zapier", "site": "https://zapier.com/pricing", "aff": ""},
    "pabbly": {"name": "Pabbly Connect", "site": "https://www.pabbly.com/connect/", "aff": ""},
}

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

GUIDES = [
    {
        "slug": "beehiiv-review-for-agencies.html",
        "tools": ["beehiiv", "kit", "mailerlite"],
        "tag": "Email & newsletters",
        "title": "beehiiv for agencies and SMBs: when a newsletter-first platform is the right call",
        "summary": "beehiiv is built for publishing and growing a newsletter, not for running a shop's email. Here's who it suits, what each plan unlocks, and when to look elsewhere.",
        "body": """
<p>beehiiv started life as a newsletter platform, and it still thinks like one. Every issue can live on a hosted website as well as in the
inbox, and the plans are built around growing and earning from an audience. That makes it a strong fit for some agencies and small
businesses, and the wrong tool for others.</p>

<h2>The short answer</h2>
<table>
<thead><tr><th>If your job is…</th><th>beehiiv fit</th></tr></thead>
<tbody>
<tr><td>Publishing a regular newsletter that builds authority or brings in revenue</td><td>Strong</td></tr>
<tr><td>Running newsletters for several clients from one login</td><td>Good on higher plans (more publications and seats)</td></tr>
<tr><td>Abandoned-basket emails and product recommendations for an online shop</td><td>Weak: a commerce-focused email tool will suit you better</td></tr>
<tr><td>Complex lead nurturing tied to a CRM</td><td>Check the automation and integration features carefully on a trial</td></tr>
</tbody>
</table>

<h2>What the plans unlock</h2>
<p>beehiiv's pricing page lists four plans: Free, Lite, Pro and Enterprise. As of December 2026, the page describes them like this:</p>
<ul>
<li><strong>Free:</strong> up to 2,500 subscribers, one publication, one team seat and unlimited sends. A reasonable way to test the editor and website.</li>
<li><strong>Lite:</strong> up to 100,000 subscribers, three publications and two seats, plus paid subscriptions, ad monetisation, automations and A/B testing.</li>
<li><strong>Pro:</strong> up to 250,000 subscribers, ten publications and ten seats, and removes beehiiv branding. It adds webhooks, dynamic content and advanced analytics.</li>
<li><strong>Enterprise:</strong> custom limits, single sign-on and dedicated sending IPs.</li>
</ul>
<p>Prices change, so check the current figures on [[beehiiv|beehiiv's own website]] rather than relying on any review.</p>

<h2>The agency view</h2>
<p>For an agency, the important numbers are publications and seats. Each client newsletter is usually its own publication, and each person who
writes or approves needs a seat. The Free plan's single publication and seat rules it out for client work. Removing beehiiv branding, which
most clients will expect, is listed on Pro and Enterprise only, so price your service on that basis.</p>
<p>If the client owns the newsletter, consider setting the account up in the client's name and adding your team as seats. It keeps ownership
clear if the relationship ends.</p>

<h2>Think twice if…</h2>
<ul>
<li>Email is mainly a sales channel for an online shop. Commerce-first tools handle product feeds and basket triggers better.</li>
<li>You need deep CRM-style segmentation across many lists. Test your real segments on a trial before committing.</li>
<li>You only send occasional announcements. A simpler, cheaper sender may be enough.</li>
</ul>

<h2>Alternatives worth comparing</h2>
<p>[[kit|Kit]] suits creators selling digital products alongside a newsletter. [[mailerlite|MailerLite]] is a simpler, budget-friendly
all-rounder. See our <a href="best-newsletter-platforms-for-agencies.html">newsletter platform comparison</a> for how the five main options differ.</p>

<h2>Questions to answer on a trial</h2>
<ol class="steps">
<li><strong>Import a real list</strong> and check how subscribers and tags come across.</li>
<li><strong>Build your welcome sequence</strong> and see whether the automation tools cover it.</li>
<li><strong>Publish one issue to the web</strong> and check the result on a phone.</li>
<li><strong>Invite a colleague</strong> and see whether the seat and approval set-up matches how you work.</li>
</ol>
""",
    },
    {
        "slug": "systeme-io-review-for-small-businesses.html",
        "tools": ["systeme"],
        "tag": "Funnels & email",
        "title": "Systeme.io for small businesses: one tool for funnels, email and courses",
        "summary": "Systeme.io bundles funnels, email, courses, webinars and a blog into one account. That's a big saving for some businesses and a trap for others.",
        "body": """
<p>Most small businesses end up paying for a page builder, an email tool, a course platform and a checkout separately. Systeme.io's pitch is
that you don't have to: it puts sales funnels, email marketing, online courses, evergreen webinars, a blog and an affiliate programme of
your own into one account.</p>

<h2>The short answer</h2>
<table>
<thead><tr><th>If your job is…</th><th>Systeme.io fit</th></tr></thead>
<tbody>
<tr><td>Selling a course, coaching or a digital product with a simple funnel</td><td>Strong</td></tr>
<tr><td>Replacing several small subscriptions with one</td><td>Strong</td></tr>
<tr><td>A content-led newsletter is the main product</td><td>Moderate: a newsletter-first tool may suit you better</td></tr>
<tr><td>A large e-commerce catalogue</td><td>Weak: use a dedicated shop platform</td></tr>
</tbody>
</table>

<h2>What the plans unlock</h2>
<p>Systeme.io's pricing page lists Free, Startup, Webinar and Unlimited plans, plus a "for teams" option arranged through a call. As of
December 2026, the page shows these limits:</p>
<table>
<thead><tr><th>Plan</th><th>Contacts</th><th>Funnels</th><th>Courses</th></tr></thead>
<tbody>
<tr><td>Free</td><td>2,000</td><td>3</td><td>1</td></tr>
<tr><td>Startup</td><td>5,000</td><td>10</td><td>5</td></tr>
<tr><td>Webinar</td><td>10,000</td><td>50</td><td>20</td></tr>
<tr><td>Unlimited</td><td>Unlimited</td><td>Unlimited</td><td>Unlimited</td></tr>
</tbody>
</table>
<p>Every plan lists unlimited email sends, and the page states 0% transaction fees, with payments through Stripe or PayPal. The Free plan
includes one custom domain, one blog and one automation rule, and evergreen webinars appear on the Webinar plan. Check
[[systeme|Systeme.io's website]] for current prices and the full feature list.</p>

<h2>The agency view</h2>
<p>For agencies serving coaches, consultants and course creators, Systeme.io can be a fast way to ship a complete client funnel without
stitching tools together. The trade-off is lock-in: pages, email, courses and payments all live in one place, so moving later means
rebuilding everything. Agree with the client up front who owns the account.</p>

<h2>Think twice if…</h2>
<ul>
<li>You need best-in-class email features such as advanced segmentation and detailed deliverability reporting. A specialist email tool goes deeper.</li>
<li>You already have a website you like. Systeme.io is strongest when it hosts the funnel pages too.</li>
<li>You sell physical products at volume. A dedicated shop platform is a better base.</li>
</ul>

<h2>Questions to answer on the free plan</h2>
<ol class="steps">
<li><strong>Build one complete funnel:</strong> an opt-in page, a thank-you page and a three-email follow-up.</li>
<li><strong>Connect Stripe or PayPal</strong> and run a test purchase.</li>
<li><strong>Upload one course module</strong> and view it as a student.</li>
<li><strong>Decide what you would cancel</strong> if you moved over, and compare the total cost.</li>
</ol>
""",
    },
    {
        "slug": "aweber-review-for-small-businesses.html",
        "tools": ["aweber", "mailerlite", "getresponse", "beehiiv"],
        "tag": "Email & newsletters",
        "title": "AWeber for small businesses: who it still suits, and the plan that matters",
        "summary": "One of the longest-running email platforms, with a plan where AWeber builds your set-up for you. Here's who it fits and what to check first.",
        "body": """
<p>AWeber has been sending email for small businesses for decades, and it shows in the basics: dependable autoresponders, plenty of templates
and round-the-clock support. It doesn't try to be a newsletter network or a funnel builder. That's either its strength or its limit,
depending on the job you need done.</p>

<h2>The short answer</h2>
<table>
<thead><tr><th>If your job is…</th><th>AWeber fit</th></tr></thead>
<tbody>
<tr><td>Straightforward email for a local or service business</td><td>Strong</td></tr>
<tr><td>Getting a list, welcome series and sign-up form built for you</td><td>Strong (Done For You plan)</td></tr>
<tr><td>Running a newsletter as the product, with ads and paid subscriptions</td><td>Moderate: a newsletter-first platform suits you better</td></tr>
<tr><td>Funnels, courses and checkout in one place</td><td>Weak: look at all-in-one tools</td></tr>
</tbody>
</table>

<h2>What the plans unlock</h2>
<p>AWeber's pricing page lists three paid plans, Lite, Plus and Done For You, and links to a separate free option. As of December 2026:</p>
<ul>
<li><strong>Lite:</strong> three email automations, three landing pages, three users, one list and one custom segment, with e-commerce at a 1.0% transaction fee.</li>
<li><strong>Plus:</strong> unlimited automations, landing pages, users, lists and segments, with e-commerce at a 0.6% fee and priority 24/7 support.</li>
<li><strong>Done For You:</strong> everything in Plus, and AWeber's team builds your email template, landing pages, sign-up form and welcome series over seven days, with a one-to-one set-up call and 30 days of edits. It's aimed at lists of up to 500 subscribers.</li>
</ul>
<p>The page also lists an AI writing assistant, an AI subject line assistant and AI landing page and form builders, without saying clearly
which plans include them. Check [[aweber|AWeber's pricing page]] for current prices and AI feature availability.</p>

<h2>The agency view</h2>
<p>Lite's limit of one list and three automations is tight for any business with more than one offer. Plus is the realistic plan, and its
unlimited users make it easy to give a client and your team access to the same account. The pricing page doesn't mention agency
features such as managing several client accounts from one login, so ask AWeber before you plan a multi-client set-up.</p>
<p>Done For You is aimed at business owners who'd otherwise hire someone, so for an agency it's a competitor more than a tool.</p>

<h2>Think twice if…</h2>
<ul>
<li>You need sophisticated, multi-branch automations. Test your most complex sequence on a trial first.</li>
<li>You want growth features such as referral programmes or recommendation networks. Newsletter-first platforms lead here.</li>
<li>You sell a lot through email. Compare the transaction fee with a dedicated checkout.</li>
</ul>

<h2>Alternatives worth comparing</h2>
<p>[[mailerlite|MailerLite]] for a simple, budget-friendly sender, [[getresponse|GetResponse]] if you also want webinars and funnels,
and [[beehiiv|beehiiv]] if the newsletter itself is the product. Our <a href="best-newsletter-platforms-for-agencies.html">newsletter platform comparison</a>
puts all five side by side.</p>
""",
    },
    {
        "slug": "best-newsletter-platforms-for-agencies.html",
        "tools": ["beehiiv", "kit", "mailerlite", "getresponse", "aweber"],
        "tag": "Email & newsletters",
        "title": "Newsletter platforms for agencies and SMBs: beehiiv vs Kit vs MailerLite vs GetResponse vs AWeber",
        "summary": "Five platforms, five different philosophies. Which one fits a client-facing agency, and which fits a business growing its own list.",
        "body": """
<p>Most "best email platform" lists rank tools as if every buyer wanted the same thing. Agencies and small businesses don't.
A newsletter-led business needs growth and monetisation tools. A service business needs reliable automations and landing pages.
An agency managing several clients needs clean account separation. This guide sorts the five most common choices by the job they do best.</p>

<h2>The short answer</h2>
<table>
<thead><tr><th>If you mainly need…</th><th>Start with</th><th>Why</th></tr></thead>
<tbody>
<tr><td>A newsletter that is the product</td><td>beehiiv</td><td>Built around publishing, audience growth and monetisation</td></tr>
<tr><td>Creator-style funnels and digital products</td><td>Kit</td><td>Visual automations, landing pages and product sales in one place</td></tr>
<tr><td>Simple, affordable email for a small business</td><td>MailerLite</td><td>Clean editor and a low-friction learning curve</td></tr>
<tr><td>Email plus webinars and funnels</td><td>GetResponse</td><td>Broadest all-in-one marketing suite of the five</td></tr>
<tr><td>A long-established, straightforward sender</td><td>AWeber</td><td>Mature autoresponders, templates and support</td></tr>
</tbody>
</table>

<h2>beehiiv</h2>
<p>beehiiv was built for newsletters first. Posts live on a hosted website as well as in the inbox, and growth tools such as a built-in
referral programme and recommendations from other newsletters are core features, not add-ons. It also offers ways to earn from a list,
including an ad network and paid subscriptions.</p>
<p><strong>Best for:</strong> businesses where the newsletter itself drives revenue or authority. <strong>Think twice if:</strong> you need complex
e-commerce or CRM-style automations.</p>

<h2>Kit (formerly ConvertKit)</h2>
<p>Kit is aimed at creators and expert-led businesses. Its visual automation builder makes it easy to map a subscriber's journey,
and it combines landing pages, forms and selling digital products in one account.</p>
<p><strong>Best for:</strong> consultants, coaches and agencies selling courses, templates or productised services.
<strong>Think twice if:</strong> you send highly designed, image-heavy campaigns.</p>

<h2>MailerLite</h2>
<p>MailerLite's strength is simplicity. The drag-and-drop editor, landing pages and automations are straightforward enough to hand to a
client or a junior team member, which matters when you set up email for small businesses that will run it themselves.</p>
<p><strong>Best for:</strong> small businesses and agencies setting up email for clients on tighter budgets.
<strong>Think twice if:</strong> you need advanced segmentation or multi-step sales funnels.</p>

<h2>GetResponse</h2>
<p>GetResponse goes beyond email, adding webinars, conversion funnels and marketing automation. For an SMB that wants one tool instead of
three, that breadth is the selling point.</p>
<p><strong>Best for:</strong> businesses that run webinars or lead-generation funnels. <strong>Think twice if:</strong> you only need a newsletter;
you'll pay for features you won't use.</p>

<h2>AWeber</h2>
<p>AWeber is one of the longest-running email platforms. Autoresponders, templates and list management are mature and dependable.</p>
<p><strong>Best for:</strong> businesses that want a proven sender without a steep learning curve. <strong>Think twice if:</strong> you want
newsletter-growth features like referral programmes built in.</p>

<h2>How to choose in 10 minutes</h2>
<ol class="steps">
<li><strong>Name the job.</strong> Is the newsletter the product, a sales channel, or a client deliverable?</li>
<li><strong>List your must-have integrations</strong> (CRM, checkout, website builder) and check each platform supports them.</li>
<li><strong>Price your list size in 12 months, not today.</strong> Costs scale with subscribers, so compare at the size you expect to reach.</li>
<li><strong>Run a free trial with a real automation</strong>, such as a welcome sequence, before migrating anything.</li>
</ol>
<p class="meta">Pricing and plans change often, so check each vendor's current pricing page before you commit.</p>
""",
    },
    {
        "slug": "social-media-schedulers-for-agencies.html",
        "tools": ["publer", "socialpilot", "socialbee", "vistasocial", "metricool"],
        "tag": "Social media",
        "title": "Social media schedulers for agencies: how to choose between Publer, SocialPilot, SocialBee, Vista Social and Metricool",
        "summary": "Scheduling is the easy part. Client workspaces, approvals and reporting are what separate agency tools from solo tools.",
        "body": """
<p>Every scheduler can queue a post. The differences that matter to agencies sit around the scheduling: separating clients,
getting posts approved, and proving results at the end of the month. Use those three tests to narrow the field.</p>

<h2>The three agency tests</h2>
<ol class="steps">
<li><strong>Client separation.</strong> Can each client have their own workspace, brand assets and connected profiles, without staff seeing everything?</li>
<li><strong>Approvals.</strong> Can a client approve or comment on posts without needing a paid seat?</li>
<li><strong>Reporting.</strong> Can you produce a branded report the client will actually read, without rebuilding it in slides?</li>
</ol>

<h2>How the five compare at a glance</h2>
<table>
<thead><tr><th>Tool</th><th>Stands out for</th><th>Good fit</th></tr></thead>
<tbody>
<tr><td>SocialPilot</td><td>Client management and white-label reports</td><td>Agencies with many small clients</td></tr>
<tr><td>Vista Social</td><td>Scheduling, social inbox and reporting in one place</td><td>Agencies that also handle community management</td></tr>
<tr><td>Metricool</td><td>Analytics depth, including ads reporting</td><td>Teams where reporting is the main deliverable</td></tr>
<tr><td>SocialBee</td><td>Category-based queues that recycle evergreen content</td><td>Consultants and SMBs posting consistently with a small team</td></tr>
<tr><td>Publer</td><td>Fast bulk scheduling across many networks</td><td>Lean teams and freelancers managing several brands</td></tr>
</tbody>
</table>

<h2>Which questions to ask on a trial</h2>
<ul class="checklist">
<li>Connect two real client profiles and set up separate workspaces. How long did it take?</li>
<li>Send a post for approval to someone outside your team. What did they need to do?</li>
<li>Export last month's report. Would you send it to a client unedited?</li>
<li>Check how pricing scales when you add the next five clients, not just your first one.</li>
</ul>

<h2>Where AI features fit</h2>
<p>Most schedulers now include AI caption writing and repurposing. These save time on first drafts, but they rarely decide which tool
you should pick. Choose on the three agency tests, then treat AI features as a tiebreaker.</p>
<p class="meta">Features and plans change frequently. Check each vendor's current pricing page before committing.</p>
""",
    },
    {
        "slug": "make-vs-zapier-vs-pabbly-connect.html",
        "tools": ["make", "zapier", "pabbly"],
        "tag": "Automation",
        "title": "Make vs Zapier vs Pabbly Connect: picking an automation tool for a small agency",
        "summary": "One is the easiest, one is the most flexible, one competes hard on price. Here's how to match them to the workflows you actually run.",
        "body": """
<p>Automation is where small agencies win back hours: new leads into the CRM, onboarding emails for new clients, reports pulled together
automatically. The three tools most teams compare are Zapier, Make and Pabbly Connect. They overlap a lot, so the right choice depends on
how complex your workflows are and how much volume you run.</p>

<h2>The short answer</h2>
<table>
<thead><tr><th>Tool</th><th>Choose it when</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Zapier</td><td>You want the biggest app library and the simplest setup</td><td>Costs can climb as task volume grows</td></tr>
<tr><td>Make</td><td>Your workflows branch, loop or transform data</td><td>A steeper learning curve for non-technical staff</td></tr>
<tr><td>Pabbly Connect</td><td>Budget matters most and your apps are supported</td><td>A smaller app library; confirm your integrations first</td></tr>
</tbody>
</table>

<h2>Zapier</h2>
<p>Zapier's strength is reach and ease of use. It connects to more apps than either alternative, and its step-by-step builder is easy for
anyone on the team to follow. For simple two- or three-step automations, it is usually the quickest route to "working".</p>

<h2>Make</h2>
<p>Make uses a visual canvas where you can see the whole scenario: routers, filters, iterators and error handling. That makes it the most
flexible of the three for multi-branch workflows, such as routing leads differently by source or processing every row of a spreadsheet.</p>

<h2>Pabbly Connect</h2>
<p>Pabbly Connect competes mainly on price. If your tools are on its integration list and your workflows are straightforward, it can be the
cheapest way to run high volumes. Check the integration list before anything else.</p>

<h2>A simple way to decide</h2>
<ol class="steps">
<li><strong>Write down your top five workflows</strong> and count the steps in each.</li>
<li><strong>Estimate monthly volume</strong> (how many leads, orders or form fills each workflow handles).</li>
<li><strong>Check every app in those workflows</strong> is supported natively by each tool.</li>
<li><strong>Build your most complex workflow on a free plan</strong> in your top two choices. The one you finish first is usually the right one.</li>
</ol>
<p class="meta">Pricing models differ between these tools and change often, so compare against each vendor's current pricing page.</p>
""",
    },
]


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
<p class="meta">Last updated {UPDATED}</p>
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
    urls = ["", "guides/", "about.html", "disclosure.html", "privacy.html"] + [f"guides/{g['slug']}" for g in GUIDES]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{BASE_URL}/{u}</loc></url>\n" for u in urls)
        + "</urlset>\n"
    )


if __name__ == "__main__":
    build()
    print("Built into", OUT)
