#!/usr/bin/env python3
"""
Generates the SEO landing pages for seora.tech from one shared template.
Run:  python3 _build_pages.py
Each page = folder/index.html so URLs are clean (/etsy-tag-generator/).
Edit PAGES below to change content; re-run to regenerate.
"""
import os, re, json, base64

ROOT = os.path.dirname(os.path.abspath(__file__))
APP = "https://apps.apple.com/us/app/seora-ai/id6761387713"

# reuse the icon already embedded in index.html so nav stays identical
idx = open(os.path.join(ROOT, "index.html")).read()
ICON = re.search(r'<img class="logo-mark" src="([^"]+)"', idx).group(1)

CSS = """
:root{--cream:#F5EDDC;--papaya:#E8703A;--yam:#D67B3E;--honey:#E8B547;--sage:#7A9266;--forest:#3F5641;--blossom:#F5C5C5;--cobalt:#4A6FA5;--ink:#2A2420;--rust:#5C3A1E;}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{font-family:'Inter',sans-serif;background:var(--cream);color:var(--ink);line-height:1.65;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:'Fraunces',serif;line-height:1.1;font-weight:900;letter-spacing:-0.01em}
a{color:inherit;text-decoration:none}
.wrap{max-width:1140px;margin:0 auto;padding:0 28px}
.eyebrow{font-size:.78rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
.btn{display:inline-block;font-weight:700;font-size:1rem;padding:16px 30px;border-radius:999px;transition:transform .15s,background .15s}
.btn-primary{background:var(--papaya);color:var(--cream)}.btn-primary:hover{background:var(--yam);transform:translateY(-2px)}
.btn-cream{background:var(--cream);color:var(--ink)}.btn-cream:hover{background:#fff;transform:translateY(-2px)}
nav{position:sticky;top:0;z-index:50;background:rgba(245,237,220,.92);backdrop-filter:blur(8px);border-bottom:1px solid rgba(92,58,30,.16)}
.nav-in{display:flex;align-items:center;justify-content:space-between;padding:16px 28px;max-width:1140px;margin:0 auto}
.logo{font-family:'Fraunces',serif;font-weight:900;font-size:1.6rem;color:var(--forest);display:flex;align-items:center;gap:9px}
.logo-mark{width:34px;height:34px;border-radius:9px;border:1px solid rgba(92,58,30,.18)}
.nav-links{display:flex;gap:28px;align-items:center}.nav-links a{font-weight:600;font-size:.95rem}
.nav-links a.text-link:hover{color:var(--papaya)}.nav-cta{padding:11px 22px;font-size:.92rem}
.hero{padding:56px 0 40px}
.hero .eyebrow{color:var(--papaya)}
.hero h1{font-size:3.4rem;margin:14px 0 18px;max-width:820px}
.hero p.lede{font-size:1.25rem;color:var(--rust);max-width:720px;font-weight:500;margin-bottom:28px}
.hero-actions{display:flex;gap:14px;flex-wrap:wrap;align-items:center}
.hero-note{color:var(--rust);font-size:.9rem;font-weight:500;margin-top:14px}
article{padding:24px 0 72px}
.prose{max-width:760px}
.prose h2{font-size:2rem;margin:52px 0 14px;color:var(--ink)}
.prose h3{font-size:1.35rem;margin:32px 0 10px}
.prose p{font-size:1.08rem;margin:0 0 18px;color:#3d332c}
.prose ul,.prose ol{margin:0 0 20px 24px;font-size:1.05rem}
.prose li{margin-bottom:8px}
.prose strong{color:var(--ink)}
.callout{background:#FBF5E7;border-left:6px solid var(--papaya);border-radius:0 18px 18px 0;padding:22px 26px;margin:28px 0;font-size:1.05rem}
.callout.forest{border-left-color:var(--forest)}.callout.honey{border-left-color:var(--honey)}
.example{background:var(--forest);color:var(--cream);border-radius:20px;padding:26px 28px;margin:24px 0;font-size:.98rem}
.example .lbl{font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--honey);font-weight:700;margin-bottom:8px}
.example p{color:var(--cream);margin:0 0 12px}.example p:last-child{margin:0}
.example code{font-family:ui-monospace,Menlo,monospace;font-size:.92rem;color:var(--cream);opacity:.95}
.cta-band{background:var(--papaya);border-radius:32px;padding:56px 44px;text-align:center;margin:56px 0 0}
.cta-band h2{color:var(--cream);font-size:2.4rem;margin:0 0 10px}
.cta-band p{color:var(--cream);font-size:1.1rem;margin-bottom:26px;opacity:.95}
.faq{margin-top:12px}
.faq details{background:#FBF5E7;border:1px solid rgba(92,58,30,.16);border-radius:16px;padding:18px 22px;margin-bottom:12px}
.faq summary{cursor:pointer;font-weight:700;font-size:1.05rem;list-style:none;display:flex;justify-content:space-between;align-items:center}
.faq summary::after{content:"+";color:var(--papaya);font-size:1.4rem;font-weight:400}
.faq details[open] summary::after{content:"−"}
.faq details p{margin:12px 0 0;color:#3d332c;font-size:1rem}
.related{background:#FBF5E7;padding:56px 0}
.related h2{font-size:1.6rem;margin-bottom:22px}
.related-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.related a{background:var(--cream);border:1px solid rgba(92,58,30,.16);border-radius:16px;padding:20px;font-weight:600;display:block}
.related a:hover{border-color:var(--papaya);color:var(--papaya)}
.related a span{display:block;font-size:.85rem;color:var(--rust);font-weight:500;margin-top:4px}
footer{background:var(--ink);color:var(--cream);padding:48px 0 30px}
.foot-top{display:flex;justify-content:space-between;gap:30px;flex-wrap:wrap}
.foot-logo{font-family:'Fraunces',serif;font-weight:900;font-size:1.6rem}
.foot-tag{color:rgba(245,237,220,.62);font-size:.95rem;margin-top:6px;max-width:300px}
.foot-links{display:flex;gap:24px;flex-wrap:wrap}.foot-links a{font-weight:600;font-size:.95rem;color:rgba(245,237,220,.85)}
.foot-links a:hover{color:var(--honey)}
.foot-bottom{margin-top:34px;padding-top:20px;border-top:1px solid rgba(245,237,220,.16);font-size:.85rem;color:rgba(245,237,220,.55)}
@media(max-width:860px){.hero h1{font-size:2.4rem}.related-grid{grid-template-columns:1fr}.nav-links .text-link{display:none}.cta-band{padding:40px 24px}.cta-band h2{font-size:1.8rem}}
@media(max-width:480px){.wrap{padding:0 20px}.hero h1{font-size:2rem}.hero-actions .btn{width:100%;text-align:center}}
"""

def page_html(p):
    faq_ld = {
        "@context":"https://schema.org","@type":"FAQPage",
        "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p["faq"]]
    }
    breadcrumb_ld = {
        "@context":"https://schema.org","@type":"BreadcrumbList",
        "itemListElement":[
            {"@type":"ListItem","position":1,"name":"Seora AI","item":"https://seora.tech/"},
            {"@type":"ListItem","position":2,"name":p["h1"],"item":f"https://seora.tech/{p['slug']}/"}
        ]
    }
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in p["faq"])
    related = "".join(
        f'<a href="/{s}/">{PAGES_BY_SLUG[s]["short"]}<span>{PAGES_BY_SLUG[s]["blurb"]}</span></a>'
        for s in p["related"]
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
<link rel="canonical" href="https://seora.tech/{p["slug"]}/">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#E8703A">
<meta name="apple-itunes-app" content="app-id=6761387713">
<link rel="icon" type="image/png" href="/assets/icon-96.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Seora AI">
<meta property="og:url" content="https://seora.tech/{p["slug"]}/">
<meta property="og:title" content="{p["og_title"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:image" content="https://seora.tech/assets/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@SeoraApp">
<meta name="twitter:title" content="{p["og_title"]}">
<meta name="twitter:description" content="{p["desc"]}">
<meta name="twitter:image" content="https://seora.tech/assets/og-image.png">
<script type="application/ld+json">{json.dumps(faq_ld)}</script>
<script type="application/ld+json">{json.dumps(breadcrumb_ld)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<nav><div class="nav-in">
  <a href="/" class="logo"><img class="logo-mark" src="{ICON}" alt="Seora">Seora</a>
  <div class="nav-links">
    <a href="/#features" class="text-link">Features</a>
    <a href="/#pricing" class="text-link">Pricing</a>
    <a href="{APP}" class="btn btn-primary nav-cta">Get the app</a>
  </div>
</div></nav>

<header class="hero"><div class="wrap">
  <p class="eyebrow">{p["eyebrow"]}</p>
  <h1>{p["h1"]}</h1>
  <p class="lede">{p["lede"]}</p>
  <div class="hero-actions">
    <a href="{APP}" class="btn btn-primary">Start your 7-day free trial</a>
    <a href="#how" class="btn btn-cream">See how it works</a>
  </div>
  <p class="hero-note">Free for 7 days &middot; $9.99/mo after &middot; iOS &middot; Cancel anytime</p>
</div></header>

<article><div class="wrap"><div class="prose">
{p["body"]}
<h2>Frequently asked</h2>
<div class="faq">{faq_html}</div>
<div class="cta-band">
  <h2>{p["cta_h"]}</h2>
  <p>{p["cta_p"]}</p>
  <a href="{APP}" class="btn btn-cream">Download Seora on the App Store</a>
</div>
</div></div></article>

<section class="related"><div class="wrap">
  <h2>More guides for Etsy &amp; POD sellers</h2>
  <div class="related-grid">{related}</div>
</div></section>

<footer><div class="wrap">
  <div class="foot-top">
    <div><div class="foot-logo">Seora</div><p class="foot-tag">Etsy &amp; TikTok Shop listing generator for print on demand sellers. Built by a seller, not a tech company.</p></div>
    <div class="foot-links">
      <a href="{APP}">Download</a><a href="/#features">Features</a><a href="/#pricing">Pricing</a>
      <a href="/privacy.html">Privacy</a><a href="/terms.html">Terms</a><a href="mailto:hello@seora.tech">Contact</a><a href="https://instagram.com/seoraapp">Instagram</a>
    </div>
  </div>
  <div class="foot-bottom">&copy; 2026 Seora AI. All rights reserved. &nbsp;&middot;&nbsp; seora.tech</div>
</div></footer>
</body>
</html>
"""

# ---------------------------------------------------------------- content
PAGES = [
{
 "slug":"etsy-listing-generator",
 "short":"Etsy listing generator",
 "blurb":"Title, 13 tags and description in 30 seconds",
 "title":"Etsy Listing Generator — Full Listings in 30 Seconds | Seora AI",
 "og_title":"Etsy Listing Generator — full optimized listings in 30 seconds",
 "desc":"AI Etsy listing generator built by a $1M+ seller. Type your product, get an optimized title, all 13 tags and a full description in 30 seconds. Includes a USPTO trademark check.",
 "eyebrow":"Etsy listing generator · built for print on demand",
 "h1":"An Etsy listing generator that writes the whole thing.",
 "lede":"Title, all 13 tags, and a full description — optimized for how Etsy search actually works in 2026 — in about 30 seconds. Then checked against the USPTO trademark database before you publish.",
 "body":"""
<p>Most "Etsy SEO tools" hand you a spreadsheet of keywords and leave you to write the listing yourself. That's the slow part. Seora skips it: describe your product once and get a finished, paste-ready listing back — the way a seller who's written thousands of them would write it.</p>

<h2 id="how">How the Etsy listing generator works</h2>
<ol>
  <li><strong>Type what you're selling.</strong> Product type, the design or theme, who it's for, and any details that matter (material, occasion, style). Save your shop info once and it auto-fills your voice, audience, and niche on every listing.</li>
  <li><strong>Generate.</strong> In about 30 seconds you get a long-tail keyword title, all 13 tags under Etsy's 20-character limit, and a full description with the keywords woven in naturally — not stuffed.</li>
  <li><strong>Trademark check, then paste.</strong> Every word is checked against millions of USPTO records. Green means go. Tap Copy All and paste it straight into Etsy.</li>
</ol>

<div class="example">
  <div class="lbl">Example — a Comfort Colors dog-mom tee</div>
  <p><strong>Title:</strong> <code>Dog Mom Shirt, Comfort Colors Dog Mama Tee, Dog Lover Gift, Rescue Dog Mom Sweatshirt Alternative, Mothers Day Gift for Her</code></p>
  <p><strong>Tags:</strong> <code>dog mom shirt · dog mama tee · comfort colors · dog lover gift · rescue dog mom · dog mom gift · fur mama shirt · pet parent tee · dog owner shirt · gift for her · mothers day gift · dog mom sweatshirt · oversized dog tee</code></p>
  <p><strong>Description:</strong> opens with the buyer's search intent, covers fit, fabric, care and shipping, and closes with the gifting angle — around 350 words, no filler.</p>
</div>

<h2>What makes a listing rank on Etsy in 2026</h2>
<p>Etsy's search has shifted hard toward <strong>buyer intent and conversion signals</strong>, not just keyword matching. Three things matter more than they used to:</p>
<ul>
  <li><strong>The first few words of your title.</strong> Etsy truncates titles in search results and weights the front. Your strongest, most-searched phrase goes first — every time.</li>
  <li><strong>All 13 tags, all different.</strong> Tags that repeat words already in your title are wasted. The generator fills every slot with distinct, multi-word phrases buyers actually type.</li>
  <li><strong>A description that reads like a human wrote it.</strong> Etsy now uses description text for relevance. Keyword-stuffed blocks hurt you; natural, specific copy that answers a buyer's questions helps.</li>
</ul>
<p>Seora bakes those rules in so you don't have to remember them on listing #47 of the afternoon.</p>

<h2>Built for print on demand sellers specifically</h2>
<p>Generic AI writers don't know that a Comfort Colors 1717 fits differently than a Bella Canvas 3001, that "personalized" and "custom" pull different buyers, or that a Christmas ornament listing needs to be live by early October. Seora does — it was built by a seller who did over $1M on Etsy in print on demand before writing a line of code.</p>

<div class="callout forest"><strong>Why the trademark check matters here:</strong> POD sellers get hit with takedowns constantly for phrases they didn't know were registered — "Boy Mom," "Girl Dad," "Mama Bear" all have live marks. One bad-faith report can suspend a shop. Seora checks before you list, not after. <a href="/etsy-trademark-check/" style="color:var(--forest);text-decoration:underline">How the Etsy trademark check works &rarr;</a></div>

<h2>Etsy listing generator vs. eRank, Marmalead and EverBee</h2>
<p>Those are <strong>research</strong> tools — they tell you what's selling and which keywords have volume. They're genuinely useful, and Seora doesn't replace them. What none of them do is write the listing. After the research is done you're still staring at a blank title field. Seora is the step after research: it turns the keywords you found into a finished, trademark-checked listing you can paste. Many sellers use both.</p>
""",
 "faq":[
  ("Is Seora's Etsy listing generator free?","There's a 7-day free trial with full access to every feature. After that it's $9.99/month or $79.99/year with unlimited listings — no per-listing caps."),
  ("Does it work for products besides t-shirts?","Yes. Mugs, sweatshirts, hoodies, tote bags, tumblers, ornaments, wall art, digital downloads — anything you list on Etsy. It's tuned for print on demand but the SEO rules apply to any listing."),
  ("Can it push listings straight to Etsy?","Not directly — Etsy's API doesn't allow third-party publishing for most sellers. Seora gives you a Copy All button so the whole listing pastes into Etsy in one tap. It can push products to Printify if you connect your Printify account."),
  ("Is this an iPhone app or a website?","Seora is an iOS app, built for listing from your phone while you're already in Printify, Canva or your Etsy shop app. There's no desktop version."),
  ("Will AI-generated listings get my shop penalized?","No. Etsy doesn't penalize how a listing was written — it ranks on relevance and conversion. Seora writes natural, specific copy that reads like a real seller wrote it, which is exactly what Etsy rewards.")
 ],
 "cta_h":"Your next listing takes 30 seconds.",
 "cta_p":"Free for 7 days. Built by a seller with $1M+ in Etsy sales.",
 "related":["etsy-tag-generator","etsy-trademark-check","print-on-demand-listing-tool"]
},
{
 "slug":"etsy-tag-generator",
 "short":"Etsy tag generator",
 "blurb":"All 13 tags, no repeats, under the limit",
 "title":"Etsy Tag Generator — All 13 Tags, Done Right | Seora AI",
 "og_title":"Etsy Tag Generator — 13 tags that actually get you found",
 "desc":"Free-to-try Etsy tag generator that fills all 13 tag slots with distinct, buyer-intent phrases under 20 characters. Built into a full listing generator with a USPTO trademark check.",
 "eyebrow":"Etsy tag generator · 13 tags, zero wasted slots",
 "h1":"Etsy tags are where most listings quietly fail.",
 "lede":"Thirteen slots, twenty characters each, and almost every seller fills them with the same words already in the title. Seora generates all 13 as distinct, buyer-intent phrases — every time.",
 "body":"""
<p>Etsy gives you 13 tags. Each one is a separate chance to match a search. Most listings burn half of them on repeats of the title, single words nobody searches, or phrases over the 20-character limit that get silently cut. Fixing tags is the single fastest SEO win on Etsy — and it's tedious to do by hand, which is why nobody does it well.</p>

<h2 id="how">How the Etsy tag generator works</h2>
<p>Seora doesn't generate tags in isolation. It writes the title first, then fills the 13 tags with phrases that <strong>don't repeat</strong> what the title already covers — so title and tags together reach the widest possible set of searches. Every tag is checked to be under 20 characters, and every tag is a multi-word phrase a buyer might type, not a lone adjective.</p>

<div class="example">
  <div class="lbl">Example — a "lake life" sweatshirt</div>
  <p><strong>Title already covers:</strong> lake life sweatshirt, lake house, summer crewneck</p>
  <p><strong>So the 13 tags cover everything else:</strong> <code>lake shirt · lake vacation · boating gift · lake mom · lake trip tee · summer sweatshirt · vacation shirt · lake lover gift · lake day · cabin gift · lakehouse decor · gift for boater · weekend crewneck</code></p>
</div>

<h2>The 5 tag rules Seora follows automatically</h2>
<ol>
  <li><strong>Use all 13.</strong> An empty slot is a search you can't win. This sounds obvious; a shocking number of listings leave slots blank.</li>
  <li><strong>Multi-word phrases, not single words.</strong> "shirt" competes with millions of listings. "lake mom shirt" competes with hundreds and matches what buyers actually type.</li>
  <li><strong>Don't repeat title words.</strong> Etsy already indexes your title. A tag that just repeats it adds nothing — spend it on a phrase the title didn't reach.</li>
  <li><strong>Stay under 20 characters.</strong> Etsy hard-caps tags. Anything longer either gets rejected or you end up truncating it into gibberish.</li>
  <li><strong>Mix intent types.</strong> Product tags ("lake sweatshirt"), gift tags ("gift for boater"), occasion tags ("summer vacation"), and audience tags ("lake mom"). Different buyers search different ways — cover all four.</li>
</ol>

<h2>Free Etsy tag generators vs. Seora</h2>
<p>There are free tag generators online. Most spit out single words or repeat your title back at you, and none of them check the phrases against the trademark database. Seora is one part of a full listing generator: you get the tags <em>and</em> the title <em>and</em> the description written to work together — plus every word checked against millions of USPTO records so a tag like "boy mom" doesn't get your listing pulled.</p>

<div class="callout"><strong>The trademark trap in tags:</strong> tags are where sellers most often use a protected phrase without realizing it, because tags feel throwaway. They aren't — Etsy treats a trademarked tag exactly like a trademarked title. <a href="/etsy-trademark-check/" style="text-decoration:underline">See how the trademark check works &rarr;</a></div>
""",
 "faq":[
  ("Should Etsy tags be single words or phrases?","Phrases. Etsy matches multi-word tags to multi-word searches, and buyers type phrases like \"dog mom shirt,\" not just \"shirt.\" Single-word tags compete against millions of listings and rarely rank."),
  ("Should my tags repeat words from my title?","Mostly no. Your title is already indexed. Tags that just repeat it are wasted slots — use them for phrases the title didn't cover. The one exception is your single most important keyword, which can appear in both."),
  ("How long can an Etsy tag be?","20 characters, including spaces. Anything longer is rejected. Seora keeps every generated tag under the limit."),
  ("Do I need to fill all 13 tags?","Yes. Every empty slot is a search you can't be found for. There's no downside to using all 13 with distinct phrases."),
  ("Can I use the tag generator without the rest of the app?","The tags come as part of the full listing (title + tags + description) — that's what makes them good, since they're written to complement the title. You can use only the tags if you want; most sellers end up using all three.")
 ],
 "cta_h":"Stop leaving tag slots empty.",
 "cta_p":"All 13 tags, distinct and under the limit, in every listing. Free for 7 days.",
 "related":["etsy-listing-generator","etsy-seo-2026","etsy-trademark-check"]
},
{
 "slug":"etsy-trademark-check",
 "short":"Etsy trademark check",
 "blurb":"Catch takedown risks before you publish",
 "title":"Etsy Trademark Check — Catch Takedowns Before You List | Seora AI",
 "og_title":"Etsy trademark check — one bad-faith report can take your shop down",
 "desc":"Check Etsy listings against millions of USPTO trademark records before you publish. Built into Seora by a seller whose own shop was suspended over a bad-faith trademark claim.",
 "eyebrow":"Etsy trademark check · built from experience",
 "h1":"One trademark report can take down a shop you spent years building.",
 "lede":"Etsy sellers lose listings — and whole shops — to phrases they never knew were registered. Seora checks every word against the USPTO trademark database before you publish, not after the takedown notice.",
 "body":"""
<p>Here's how it usually goes. You list a "Boy Mom" tee because everyone else is selling one. Six months and forty listings later, someone who registered "BOY MOM" as a trademark files a report against every one of them. Etsy takes them down first and asks questions never. Enough strikes and the shop is suspended — reviews, rankings, and years of work gone. It doesn't matter that the mark was registered in bad faith, or that a hundred other shops sold the same phrase. The report is enough.</p>
<p>The founder of Seora built the trademark checker because this happened to her: a bad-faith claim on a common phrase, a demand for money to withdraw it, and a shop with $1M+ in sales permanently suspended. The checker exists so it doesn't happen to you.</p>

<h2 id="how">How the Etsy trademark check works</h2>
<ol>
  <li><strong>Every word in your listing is checked as you type.</strong> Title, tags, and description — not just the title. Tags are where sellers most often use a protected phrase without realizing it.</li>
  <li><strong>Checked against millions of USPTO records</strong>, filtered to the classes that matter for print on demand — apparel, drinkware, home goods, paper goods — so you're not buried in irrelevant hits.</li>
  <li><strong>Clear verdicts, not legalese.</strong> Green means no registered mark found. Yellow means review — there's a similar mark worth a look. Red means a live registration matches your phrase.</li>
  <li><strong>Before you publish, not after.</strong> The check runs inside the listing generator, so a flagged phrase never makes it into a live listing.</li>
</ol>

<div class="callout honey"><strong>Phrases POD sellers get flagged for constantly:</strong> Boy Mom · Girl Dad · Mama Bear · Dog Mom (in some classes) · Nurse Life · Blessed Mama · Bride Tribe · Lake Life · Wine O'Clock — all have live or pending registrations. Some are legitimate; some are bad-faith filings on common phrases. Either way, Etsy honors the report.</div>

<h2>What "clear" actually means (and doesn't)</h2>
<p>A clear result means Seora found no matching registered or pending mark in the relevant classes. It <strong>doesn't</strong> mean the phrase is guaranteed safe forever — new marks get filed every day, and trademark law has nuance no automated tool captures. Treat it as a strong first line of defense that catches the obvious problems every seller misses, not as legal advice. If you're building a brand around a phrase, a real trademark search by an attorney is still worth the money.</p>

<h2>Why no other Etsy tool does this</h2>
<p>eRank, Marmalead, EverBee, and the AI listing tools all skip trademark checking entirely. It's genuinely hard to build — it means maintaining a database of millions of USPTO records, keeping it fresh, and searching it fast enough to run inside a listing workflow. Seora is the only listing tool where the trademark check is built into the moment you write the listing, which is the only moment it actually helps.</p>

<h2>What to do if you've already been hit</h2>
<ul>
  <li><strong>Don't pay a demand to "withdraw" the report.</strong> That's how bad-faith filers make money, and paying once marks you as someone who pays.</li>
  <li><strong>Check whether the mark is even registered in the US and in your class.</strong> A Canada-only or unrelated-class mark shouldn't survive a counter-notice.</li>
  <li><strong>File Etsy's counter-notice</strong> if you have a good-faith basis. It's not fast, but it's the actual mechanism.</li>
  <li><strong>Audit the rest of your shop before the next report lands.</strong> Run every live listing through a trademark check — the filer who found one of yours will find the others.</li>
</ul>
""",
 "faq":[
  ("Does Seora check the full USPTO database?","It checks millions of USPTO trademark records, focused on the classes relevant to print on demand — apparel, drinkware, home goods, paper goods, and similar. It's designed to catch what a POD seller is likely to hit, fast enough to run while you write."),
  ("Is a \"clear\" result a legal guarantee?","No. It means no matching registered or pending mark was found in the relevant classes at the time of the check. New marks are filed daily and trademark law has nuance. It's a strong first defense, not legal advice — for a phrase you're building a brand on, talk to an attorney."),
  ("Why do common phrases like \"Boy Mom\" get flagged?","Because someone registered them. The USPTO grants marks on ordinary phrases more often than sellers expect, and some filers register common phrases specifically to report the sellers already using them. Common doesn't mean safe."),
  ("Does it check tags too, or just the title?","Title, tags, and description — everything in the listing. Tags are actually where sellers most often use a protected phrase, because tags feel low-stakes. Etsy doesn't treat them that way."),
  ("Can I check existing listings, not just new ones?","Yes. The trademark checker has its own screen in the app — paste any phrase or existing listing text and check it. Useful for auditing a shop after a takedown so the next report doesn't find more.")
 ],
 "cta_h":"Check before you list, not after the takedown.",
 "cta_p":"The only Etsy listing tool with a built-in USPTO trademark check. Free for 7 days.",
 "related":["etsy-listing-generator","etsy-tag-generator","print-on-demand-listing-tool"]
},
{
 "slug":"tiktok-shop-listing-generator",
 "short":"TikTok Shop listing generator",
 "blurb":"Different rules than Etsy — written for them",
 "title":"TikTok Shop Listing Generator for POD Sellers | Seora AI",
 "og_title":"TikTok Shop listing generator — policy-safe titles and descriptions in seconds",
 "desc":"Generate TikTok Shop listings that follow TikTok's rules: 34-80 character titles, no promotional words, 500+ character descriptions, correct brand field. Built for print on demand sellers.",
 "eyebrow":"TikTok Shop listing generator · print on demand",
 "h1":"TikTok Shop listings play by completely different rules than Etsy.",
 "lede":"No tags. Short titles. Banned words that will get a listing rejected. Seora writes TikTok Shop listings for TikTok Shop's rules — not recycled Etsy copy — in about 30 seconds.",
 "body":"""
<p>The biggest mistake POD sellers make on TikTok Shop is pasting their Etsy listing into it. Etsy rewards a 140-character keyword-stacked title and 13 tags. TikTok Shop truncates titles on mobile at 34 characters, has no tag field at all, and will flag or reject a listing for words like "best," "free," "sale," or even "trending." Same product, opposite rules.</p>

<h2 id="how">What Seora generates for TikTok Shop</h2>
<ul>
  <li><strong>A title between 34 and 80 characters</strong> with the primary keyword front-loaded into the first 34 — the part that shows before mobile truncation. Title Case, no ALL CAPS, no emojis, no ®/™ symbols.</li>
  <li><strong>A 500–2,000 character description</strong> in a conversational, creator-native tone — because TikTok Shop's "Good" quality tier (which gets 3–5× the impressions) requires 500+ characters and a structured description.</li>
  <li><strong>The right category path</strong> for your product type, mapped to TikTok Seller Center's actual taxonomy — since there are no tags, category is one of only three places your keywords can live.</li>
  <li><strong>The correct brand field</strong> — "No brand" for unbranded POD, or your exact USPTO-registered name. Brand-field mistakes are the #1 cause of listing rejection for new TikTok Shop sellers.</li>
</ul>

<h2>Words that will get your TikTok Shop listing flagged</h2>
<p>Seora scans every generated listing for TikTok's restricted terms and warns you before you publish. The categories that catch sellers off guard:</p>
<ul>
  <li><strong>Superlatives without proof:</strong> best, #1, top, greatest, most popular, ultimate</li>
  <li><strong>Hype words:</strong> amazing, incredible, trending, viral, must-have, game-changer</li>
  <li><strong>False urgency:</strong> limited time, act now, selling fast, last chance, only X left</li>
  <li><strong>Price/promo language:</strong> sale, discount, free, cheap, clearance, % off</li>
  <li><strong>Platform names:</strong> TikTok, Etsy, Amazon, eBay — none of them, anywhere in the listing</li>
</ul>
<p>Every one of those is normal on Etsy. On TikTok Shop each one is a reason for the listing to be suppressed or rejected.</p>

<div class="callout"><strong>Etsy vs. TikTok Shop, side by side:</strong> title ~140 chars vs. 34–80 · 13 tags vs. no tags · description any length vs. 500+ for full visibility · brand field optional vs. required · promotional words fine vs. banned · discovery search-first vs. video + search. Seora writes for whichever one you pick.</div>

<h2>One product, two listings, one app</h2>
<p>Most POD sellers who add TikTok Shop are already on Etsy. Seora keeps your shop info, product details, and brand voice saved once — then generates the Etsy version and the TikTok Shop version separately, each written to its own platform's rules. Same 30 seconds either way.</p>
""",
 "faq":[
  ("Does TikTok Shop have tags like Etsy?","No. There's no tag field. Keywords live in three places: the title (highest weight), the description, and the category/attribute fields. That's why the title's first 34 characters and the category choice matter so much more than on Etsy."),
  ("How long should a TikTok Shop title be?","34 to 80 characters is the sweet spot. Under 34 gets flagged by TikTok's own Product Optimizer; over 80 gets truncated. The primary keyword needs to be inside the first 34, which is what displays on mobile before the cut."),
  ("What should I put in the brand field for print on demand?","\"No brand\" — that exact phrase — unless you have a USPTO-registered trademark, in which case use the exact registered name. Don't use \"Unbranded\" or your shop name. Brand-field errors are the most common reason new listings get rejected."),
  ("Why does my Etsy description not work on TikTok Shop?","Different rules. Etsy tolerates promotional language and keyword-heavy copy; TikTok Shop bans superlatives, urgency words, and price language, and wants a conversational tone. Pasting an Etsy description usually trips several restricted-word rules at once."),
  ("Is Seora's TikTok Shop generator included, or an add-on?","Included. One subscription covers Etsy and TikTok Shop generation, the trademark checker, the profit calculator, and the niche calendar.")
 ],
 "cta_h":"Write for TikTok Shop's rules, not Etsy's.",
 "cta_p":"Policy-safe titles, full-tier descriptions, correct category and brand fields. Free for 7 days.",
 "related":["etsy-listing-generator","print-on-demand-listing-tool","etsy-seo-2026"]
},
{
 "slug":"print-on-demand-listing-tool",
 "short":"Print on demand listing tool",
 "blurb":"Printify → Seora → Etsy, from your phone",
 "title":"Print on Demand Listing Tool — Printify to Etsy in Minutes | Seora AI",
 "og_title":"The print on demand listing tool built by a $1M+ POD seller",
 "desc":"Print on demand listing tool for Etsy and TikTok Shop sellers. Connect Printify, generate optimized listings with a trademark check, calculate real profit after fees. iOS, built by a $1M+ POD seller.",
 "eyebrow":"Print on demand listing tool · Printify + Etsy + TikTok Shop",
 "h1":"The listing tool built for how print on demand sellers actually work.",
 "lede":"Not another keyword dashboard. Seora connects to your Printify account, writes the Etsy or TikTok Shop listing, checks it for trademark risk, and tells you your real margin after fees — all from your phone.",
 "body":"""
<p>Print on demand has a specific rhythm: find a niche, make a design in Canva or Kittl, set it up on a product in Printify, then write the listing and get it live before the season passes. Every tool in that chain is good at its step except the last one — the listing — which most sellers still write by hand, one at a time, in a browser tab. Seora is built to be that missing step, and to sit right where POD sellers already are: on their phone.</p>

<h2 id="how">The print on demand workflow, end to end</h2>
<ol>
  <li><strong>Connect Printify.</strong> Link your Printify account with your own API key. Seora reads your products so you're not retyping what you already set up.</li>
  <li><strong>Pick a niche.</strong> The built-in niche calendar shows what to list <em>right now</em> — seasonal windows, holidays, awareness months, sports seasons — with list-by dates so you're never publishing Halloween tees in November.</li>
  <li><strong>Generate the listing.</strong> Type the design and who it's for. Get an optimized title, 13 tags, and description for Etsy — or a policy-safe title and description for TikTok Shop — in about 30 seconds.</li>
  <li><strong>Trademark check.</strong> Every word checked against millions of USPTO records before you publish. POD is the category most exposed to takedowns; this is the step that protects the shop.</li>
  <li><strong>Check the profit.</strong> Product cost, Etsy fees, shipping, and discounts in — real margin out. Know before you list whether the price actually works.</li>
  <li><strong>Copy, paste, publish.</strong> Copy All, paste into Etsy or TikTok Seller Center, done. Or push back to Printify.</li>
</ol>

<h2>Built for POD products specifically</h2>
<p>Seora knows the difference between a Comfort Colors 1717 and a Gildan 5000, that "personalized" pulls a different buyer than "custom," and that ornament season starts in September. It was built by a seller who did over $1M in print on demand on Etsy — over 5 years and 35,000 orders — before building the tool she wished she'd had.</p>

<div class="callout forest"><strong>Why the profit calculator matters more for POD than anything else:</strong> POD margins are thin and fees stack — listing fee, transaction fee, payment processing, offsite ads, plus the base cost and shipping. Sellers routinely price a product, sell 200 of them, and discover they cleared $0.80 each. The calculator does that math before you list, not after.</div>

<h2>What Seora is not</h2>
<p>It isn't a product research tool — it won't tell you what's selling or estimate a competitor's revenue. eRank, EverBee, and Marmalead do that well, and plenty of sellers use one of them alongside Seora. Seora is the step <em>after</em> research: you know what you want to list, and you want it listed well, safely, and fast.</p>

<h2>Print on demand on TikTok Shop, too</h2>
<p>If you're adding TikTok Shop, Seora writes a separate listing for it — TikTok Shop has no tags, wants short titles, and bans a long list of words that are fine on Etsy. Same product, same 30 seconds, written for the right platform. <a href="/tiktok-shop-listing-generator/" style="text-decoration:underline">How the TikTok Shop generator works &rarr;</a></p>
""",
 "faq":[
  ("Does Seora integrate with Printify?","Yes. Connect your Printify account with your own personal access token and Seora reads your products and can push listings back. It doesn't currently integrate with Printful or Gelato."),
  ("Do I need to already sell on Etsy to use it?","No — a lot of sellers use it while setting up their first shop. It's most useful once you're listing regularly, since that's when writing listings by hand becomes the bottleneck."),
  ("Is the niche calendar just holidays?","No. It covers seasonal windows, holidays, awareness months, sports seasons, school calendars, occupation appreciation weeks, and evergreen identity niches like pet parents and hobbies — with list-by dates so you know when to publish."),
  ("Does the profit calculator know Etsy's current fees?","It's built around Etsy's fee structure — listing, transaction, payment processing, and offsite ads — plus your product cost, shipping, and any discounts. You enter your numbers; it does the math."),
  ("Is there an Android or web version?","Not yet — Seora is iOS only. It's designed to be used from your phone, in the same place you're already using Printify and the Etsy Seller app.")
 ],
 "cta_h":"Built by a POD seller. For POD sellers.",
 "cta_p":"Printify connected, trademark checked, margin calculated, listing written. Free for 7 days.",
 "related":["etsy-listing-generator","etsy-trademark-check","tiktok-shop-listing-generator"]
},
{
 "slug":"etsy-seo-2026",
 "short":"Etsy SEO in 2026",
 "blurb":"What actually ranks now, from a $1M+ seller",
 "title":"Etsy SEO in 2026 — What Actually Ranks Now | Seora AI",
 "og_title":"Etsy SEO in 2026 — what changed, what still works, what to stop doing",
 "desc":"A working seller's guide to Etsy SEO in 2026: how titles, tags and descriptions actually rank now, what changed, and the mistakes still costing sellers sales. From a $1M+ Etsy seller.",
 "eyebrow":"Etsy SEO in 2026 · from a $1M+ seller",
 "h1":"Etsy SEO in 2026: what actually ranks now.",
 "lede":"Not theory. What's changed in how Etsy search ranks listings, what still works, and the habits that are quietly costing sellers sales — from someone who wrote thousands of listings and did over $1M in sales doing it.",
 "body":"""
<p>Etsy search has changed more in the last two years than in the five before that. It used to be a keyword-matching game: stuff the right phrases into the title and tags and you'd rank. Now Etsy leans heavily on <strong>buyer behavior</strong> — click-through, conversion, favorites, reviews — layered on top of relevance. Keywords still get you in the door; how buyers respond decides whether you stay ranked. Here's what that means in practice.</p>

<h2>1. Your title's first 40 characters do most of the work</h2>
<p>Etsy truncates titles in search results and on mobile, and weights the beginning of the title more heavily for relevance. The single most-searched phrase for your product goes first, always. Not your shop name, not "Handmade," not an adjective — the phrase a buyer would type. Everything after position ~40 is supporting detail, and it's fine for it to read like a sentence rather than a keyword pile.</p>
<div class="callout"><strong>Old habit to drop:</strong> the 140-character comma-separated keyword wall. It still technically indexes, but it tanks click-through — buyers skip listings that read like spam, and low click-through now feeds back into lower ranking.</div>

<h2>2. Tags: 13 slots, 13 different phrases</h2>
<p>Every tag should be a multi-word phrase a buyer might type, under 20 characters, and different from what your title already covers. Tags that repeat title words are wasted — Etsy indexed your title already. Mix product tags, gift tags, occasion tags, and audience tags so different search styles all find you. <a href="/etsy-tag-generator/" style="text-decoration:underline">The full tag breakdown &rarr;</a></p>

<h2>3. Descriptions matter now (they didn't used to)</h2>
<p>For years Etsy said descriptions weren't used for search ranking. That's no longer true — description text feeds relevance. But it's the <em>natural</em> use of relevant terms that helps, not stuffing. Write for the buyer: what it is, who it's for, fit and fabric, care, shipping, the gifting angle. Answer the questions that would otherwise be a convo message. A description that converts is a description that ranks, because conversion is now a ranking signal.</p>

<h2>4. Conversion is the ranking factor nobody optimizes for</h2>
<p>Two listings with identical keywords: the one that gets clicked and bought more will rank higher over time. That means your first photo, your price, your reviews, and your title's readability are all SEO now. A perfectly keyworded listing with a bad photo will lose to a decently keyworded listing with a great one.</p>

<h2>5. Seasonality: list early, or don't bother</h2>
<p>Etsy's algorithm needs time to gather behavior data on a listing before it ranks well. A Christmas listing published December 10th never gets there. Seasonal listings should go live 8–10 weeks before the buying window — early October for Christmas, late March for Mother's Day, July for back-to-school. Sellers who understand this list ahead of the calendar and catch the whole wave; everyone else lists in the middle of it and wonders why nothing sells.</p>

<h2>6. Trademarks are an SEO problem too</h2>
<p>A takedown doesn't just remove one listing — it removes that listing's accumulated ranking history, favorites, and reviews. Rebuild from zero. Enough of them and the shop's overall standing takes the hit. Checking phrases against the USPTO database before listing isn't legal caution; it's protecting the SEO equity you've built. <a href="/etsy-trademark-check/" style="text-decoration:underline">How the trademark check works &rarr;</a></p>

<h2>What this looks like as a checklist</h2>
<ul>
  <li>Strongest search phrase in the first ~40 characters of the title</li>
  <li>Title readable by a human, not a comma wall</li>
  <li>All 13 tags used, all multi-word, none repeating the title, all under 20 chars</li>
  <li>Description written for the buyer, keywords used naturally, questions answered</li>
  <li>Great first photo — it's a ranking factor now</li>
  <li>Seasonal listings live 8–10 weeks ahead</li>
  <li>Every phrase trademark-checked before publishing</li>
</ul>
<p>That's the checklist Seora runs on every listing it generates — the title structure, the 13 distinct tags, the natural description, and the trademark check are built in, so listing #47 gets the same care as listing #1. <a href="/etsy-listing-generator/" style="text-decoration:underline">See how the listing generator works &rarr;</a></p>
""",
 "faq":[
  ("Do keywords still matter for Etsy SEO in 2026?","Yes — they're how Etsy decides your listing is relevant to a search at all. But relevance just gets you considered. Buyer behavior (clicks, favorites, purchases, reviews) decides how high you rank among relevant listings. Keywords are the entry ticket, not the whole game."),
  ("Should I still use all 140 characters in my Etsy title?","You can, but not as a keyword wall. Put the strongest search phrase first, then let the rest read like a sentence with supporting details. Comma-separated keyword lists hurt click-through, which now hurts ranking."),
  ("Does Etsy use the description for search?","Yes, in recent years description text contributes to relevance. Use relevant terms naturally while writing for the buyer — stuffing keywords into the description doesn't help and hurts conversion."),
  ("How far ahead should I list seasonal items?","8 to 10 weeks before the buying window. Etsy needs time to gather engagement data before a listing ranks well, so a Christmas listing published in December rarely catches the wave. Early October for Christmas, late March for Mother's Day."),
  ("How does Seora apply these rules?","Every generated listing front-loads the primary phrase in the title, fills all 13 tags with distinct multi-word phrases under 20 characters, writes a natural buyer-focused description, and runs a USPTO trademark check — so the 2026 rules are applied automatically instead of remembered manually.")
 ],
 "cta_h":"Apply the 2026 rules to every listing automatically.",
 "cta_p":"Front-loaded titles, 13 distinct tags, natural descriptions, trademark-checked. Free for 7 days.",
 "related":["etsy-listing-generator","etsy-tag-generator","etsy-trademark-check"]
},
]

PAGES_BY_SLUG = {p["slug"]: p for p in PAGES}

if __name__ == "__main__":
    for p in PAGES:
        d = os.path.join(ROOT, p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(page_html(p))
        print("wrote", p["slug"] + "/index.html")
