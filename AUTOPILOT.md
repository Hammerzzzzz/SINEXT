# SINEXT content autopilot

A weekly scheduled Claude session runs this site. This file is its brief and its queue. Edit the queue to change what gets written next.

## Each run
1. `git pull`, then take the top **2** unchecked items in the queue below.
2. Research each one from the vendors' **own** pages (pricing, features, terms) on the day. Record the month checked in the text ("As of December 2026…").
3. Write each guide as a new file `content/guides/NNN-<slug>.html` (next number), copying the format of the existing files:
   a metadata comment (slug, title, summary, tag, tools, published, updated as YYYY-MM-DD), then the HTML body.
   Sections to follow: intro, "The short answer" table, what the plans include, "The agency view", alternatives, "Questions to answer on a trial".
   800–1,300 words, UK English, plain and practical, written for agencies and small businesses.
4. Add any new tool to `content/tools.json` with `"aff": ""`. Link tools in the body with `[[key]]` or `[[key|text]]`.
5. Refresh the **oldest** existing guide: re-check its vendor facts, fix anything that changed, bump `updated`.
6. Tick the items done (`- [x]`, with the date), run `python3 build.py`, check it builds, commit source **and** `public/`.

## Hard rules
- Never claim hands-on testing, screenshots, client results or personal experience that didn't happen. Guides are research-based; the notice at the top of every guide says so.
- Never invent prices, limits or commissions. If a fact can't be read on the vendor's own page today, leave it out and send readers to the vendor page.
- Never put a tracking link in `"aff"` unless Nigel supplied it. Never remove an existing one.
- No fake reviews, star ratings, testimonials or urgency ("only 2 days left").
- Don't touch `about.html` copy, the disclosure or privacy wording, except to fix a factual error.

## Queue (top = next)
Priority goes to tools whose affiliate programmes accept new sites (marked ★), then to guides that support re-applying to stricter programmes.

- [x] Make for agencies: credits, scenarios and client work (2026-12-11) ★ Make in-app programme
- [x] Writesonic for agencies: AI search visibility (2026-12-11) ★ Writesonic via FirstPromoter
- [x] AI voiceover tools for agency video: Murf AI vs ElevenLabs (2026-12-15) ★ PartnerStack
- [x] AI search visibility tools compared: Writesonic vs Peec AI vs Semrush (2026-12-15) ★ (Peec AI on Dub)
- [x] InVideo for agencies: AI video for social media clients (2026-12-22) ★ impact.com
- [x] Gamma for agencies: AI pitch decks and client reports (2026-12-22) ★ PartnerStack
- [x] Five Make automations every small agency should run (2026-12-29) ★ Make
- [x] Buffer for small agencies and solo marketers (2026-12-29) ★ Dub
- [ ] AI website builders for small businesses: Framer vs Durable ★ Dub
- [ ] Kit for small businesses: when a creator email platform fits (supports Kit re-application)
- [ ] MailerLite for small businesses: the budget all-rounder (supports MailerLite re-application)
- [ ] GetResponse for small businesses: email plus webinars (supports GetResponse re-application)
- [ ] Systeme.io vs Kit for course and coaching businesses ★ Systeme.io (approved)
- [ ] beehiiv vs Kit for agency-run newsletters ★ beehiiv (approved)
- [ ] ElevenLabs for agencies: voice cloning, dubbing and the rules on consent ★ PartnerStack
- [ ] Descript for agencies: editing podcasts and video by editing text ★ PartnerStack
- [ ] Frase for agencies: SEO briefs and AI search content ★ Frase via FirstPromoter (https://frase.io/partners/affiliates)
- [ ] SE Ranking for small agencies: SEO and AI visibility on a budget ★ SE Ranking in-house (https://seranking.com/affiliate.html)
- [ ] ContentStudio for agencies: planning, approvals and publishing for client social ★ ContentStudio in-house (https://contentstudio.io/affiliate-program)
- [ ] Publer for small agencies: scheduling without the enterprise price ★ Publer Ambassador Program (https://publer.com/ambassador)
- [ ] Metricool for agencies: scheduling and client reports in one place ★ Metricool in-house, automatic for every account holder (https://metricool.com/affiliate-program/)
- [ ] Tidio for small businesses: live chat and AI customer service ★ Tidio via PartnerStack (https://www.tidio.com/partners/affiliate/)

When the queue runs low, add new items: tools in the niche (AI and marketing tools for agencies and SMBs) with a public affiliate programme that accepts new sites.
