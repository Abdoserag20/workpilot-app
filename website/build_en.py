#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# English version of the WorkPilot site. Mirrors build.py (Arabic) page for page.
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'en')
os.makedirs(D, exist_ok=True)

FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&display=swap" rel="stylesheet">'

NAV = [
    ('index.html','Home'),('features.html','Features'),('how.html','How it works'),
    ('gallery.html','Gallery'),('about.html','About'),('faq.html','FAQ'),
    ('reviews.html','Reviews'),('blog.html','Blog'),('contact.html','Contact'),
]

SOCIAL = '''<div class="social">
<a href="https://www.tiktok.com/@work.pilot2" aria-label="TikTok"><svg viewBox="0 0 24 24"><path d="M19.6 5.8a5.1 5.1 0 0 1-3.4-4.1V1h-3.6v13.7a2.9 2.9 0 1 1-2-2.7V8.3a6.5 6.5 0 1 0 5.6 6.4V7.7a8.6 8.6 0 0 0 4.9 1.5V5.6c-.5 0-1 .1-1.5.2z"/></svg></a>
<a href="https://www.instagram.com/workpilot.app/" aria-label="Instagram"><svg viewBox="0 0 24 24"><path d="M12 2.2c3.2 0 3.6 0 4.9.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.9.1-3.2 0-3.6 0-4.8-.1-3.3-.1-4.8-1.7-4.9-4.9-.1-1.3-.1-1.6-.1-4.8s0-3.6.1-4.8C2.4 4 4 2.4 7.2 2.3c1.2-.1 1.6-.1 4.8-.1zM12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zm5.2-9.4a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/></svg></a>
<a href="https://www.facebook.com/profile.php?id=61596721095571" aria-label="Facebook"><svg viewBox="0 0 24 24"><path d="M13.5 22v-8.2h2.8l.4-3.2h-3.2V8.5c0-.9.3-1.6 1.6-1.6h1.7V4.1c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.3H7.3v3.2h2.8V22h3.4z"/></svg></a>
</div>'''

def header(active, ar_name):
    links = ''.join(f'<a href="{h}" class="{"on" if h==active else ""}"{"aria-current=page" if h==active else ""}>{t}</a>' for h,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><header><nav class="nav" aria-label="Main navigation">
<a class="brand" href="index.html"><img src="../assets/logo.png" alt="WorkPilot logo"><span>WorkPilot<small>ورك بايلوت</small></span></a>
<div class="navlinks">{links}</div>
<a class="langsw" href="../{ar_name}" hreflang="ar" lang="ar">عربي</a>
<a class="nav-cta" href="index.html#download">Download the app</a>
</nav></header>'''

def footer():
    return f'''<footer><div class="wrap"><div class="fgrid">
<div><a class="brand" href="index.html"><img src="../assets/logo.png" alt="WorkPilot logo"><span>WorkPilot<small>ورك بايلوت</small></span></a>
<p style="color:var(--ink2);font-size:14px;margin-top:10px">An Arabic app for pricing electrical work and producing professional quotations. Egypt and the Gulf.</p>{SOCIAL}</div>
<div><h4>Site</h4><a href="features.html">Features</a><a href="how.html">How it works</a><a href="gallery.html">App gallery</a><a href="blog.html">Blog</a></div>
<div><h4>Support</h4><a href="faq.html">FAQ</a><a href="reviews.html">User reviews</a><a href="contact.html">Contact us</a></div>
<div><h4>Legal</h4><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms of use</a></div>
</div><p class="copy">WorkPilot ورك بايلوت · All rights reserved · Contact: abdoserag100@gmail.com</p>
</div></footer>'''

def page(fname, ar_name, title, desc, body, active):
    html = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="../assets/logo.png">
<meta name="twitter:card" content="summary">
<link rel="alternate" hreflang="ar" href="../{ar_name}">
<link rel="alternate" hreflang="en" href="{fname}">
{FONT}
<link rel="stylesheet" href="../style.css">
</head>
<body>
{header(active, ar_name)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>'''
    open(os.path.join(D, fname), 'w', encoding='utf-8').write(html)
    print('wrote en/' + fname)

def phone_img(src, alt, lazy=True):
    ld = ' loading="lazy"' if lazy else ''
    return f'<div class="phone shot-img"><img src="../assets/screenshots/{src}" alt="{alt}"{ld}></div>'

PHONE = phone_img('home.jpg', 'WorkPilot home dashboard from version 1.0.2', lazy=False)

I = {
 'calc':'<svg viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h3M13 11h3M8 15h3M13 15h3M8 19h8"/></svg>',
 'list':'<svg viewBox="0 0 24 24"><path d="M8 6h13M8 12h13M8 18h13M3.5 6h.01M3.5 12h.01M3.5 18h.01"/></svg>',
 'pdf':'<svg viewBox="0 0 24 24"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
 'money':'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v10M15.5 9.5c-.7-1-2-1.5-3.5-1.5-1.8 0-3 .9-3 2.2 0 2.9 6.8 1.5 6.8 4.4 0 1.3-1.4 2.4-3.8 2.4-1.6 0-3-.6-3.7-1.6"/></svg>',
 'chart':'<svg viewBox="0 0 24 24"><path d="M4 20V4M4 20h16"/><path d="M8 16v-5M12 16V8M16 16v-3"/></svg>',
 'sync':'<svg viewBox="0 0 24 24"><path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 3v4h-4"/></svg>',
 'bolt':'<svg viewBox="0 0 24 24"><path d="M13 2 4 14h6l-1 8 9-12h-6z"/></svg>',
 'shield':'<svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 4.4-3.2 7.7-8 9-4.8-1.3-8-4.6-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
 'off':'<svg viewBox="0 0 24 24"><path d="M2 2l20 20"/><path d="M8.5 8.6A8 8 0 0 1 20 12a8 8 0 0 1-1.2 4.2M15.8 15.8A8 8 0 0 1 4 12a8 8 0 0 1 2.2-5.4"/></svg>',
}

def cards(items, cols='g3'):
    out = ''.join(f'<div class="card"><div class="icon">{I[i]}</div><h3>{t}</h3><p>{p}</p></div>' for i,t,p in items)
    return f'<div class="grid {cols}">{out}</div>'

# ============ HOME ============
home_body = f'''
<div class="hero"><div class="wrap">
<div>
<span class="badge">An Arabic app for electricians and contractors</span>
<h1>Price your work <em>right</em>,<br>from the first time</h1>
<p class="lead">WorkPilot records your job items (materials, labor, transport, waste allowance), calculates the real cost and your margin, and produces a tidy <b>PDF quotation</b> you can hand to the client with confidence. Works <b>fully offline</b>, with your data synced to your account.</p>
<div class="cta-row" id="download">
<a class="btn" id="wp-dl-btn" href="https://github.com/Abdoserag20/workpilot-app/releases/latest" target="_blank" rel="noopener">Download WorkPilot free</a>
<a class="btn ghost" href="features.html">Explore the features</a>
</div>
<div class="mini"><span><i class="dot"></i>Android</span><span><i class="dot"></i>Works without internet</span><span><i class="dot"></i>Free for now</span></div>
</div>
{PHONE}
</div></div>

<div class="strip"><div class="wrap">
<div class="stat"><b id="wp-dl-count">…</b><span>App downloads</span><span class="note">A real counter from the official download record (GitHub Releases); it counts downloads, not users</span></div>
<div class="stat"><b>1.0.2</b><span>Current version</span><span class="note">Android, direct APK install</span></div>
<div class="stat"><b>100%</b><span>Works offline</span><span class="note">Sync is optional when you have internet</span></div>
</div></div>

<section><div class="wrap">
<p class="kicker">The problem</p>
<h2>Paper gets lost, and the numbers get messy</h2>
<p class="sub">Every electrician who prices on paper or in his head knows the moment he discovers a forgotten item ate the whole job's profit.</p>
{cards([
 ('list','Items get forgotten','Transport, waste allowance and small expenses get lost in the noise, and they are what eats the profit.'),
 ('money','The margin is guessed','A cut of the sale price or a markup on cost? Mixing them up loses money or scares the client away.'),
 ('pdf','The quote does not look the part','A handwritten quote weakens your position with the client, even when your work is excellent.'),
])}
</div></section>

<section style="background:var(--navy3)"><div class="wrap">
<p class="kicker">The solution</p>
<h2>WorkPilot sets the math straight from the first item</h2>
<p class="sub">Everything in the current 1.0.2 build, with no promises of features that do not exist yet.</p>
{cards([
 ('calc','Point-based pricing','Count switches and sockets the familiar point system way, with items repeated easily.'),
 ('list','Every item in one place','Materials, labor, transport and waste allowance. Record them once and no item is forgotten.'),
 ('money','Your margin, set right','Set your cut of the sale price or a markup on cost, and the app shows you the difference.'),
 ('pdf','PDF quotation','Produce a tidy PDF that matches your on-screen numbers, ready to send to the client.'),
 ('chart','Estimated vs actual','Compare the estimated cost with the actual one and see the difference from recorded costs honestly.'),
 ('sync','Account and sync','Your work is saved on your phone and synced to your account, with a calendar and reminders for your projects.'),
])}
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="features.html">All features in detail</a></div>
</div></section>

<section><div class="wrap">
<p class="kicker">How it works</p>
<h2>From the first item to the quotation in 4 steps</h2>
<p class="sub">A practical example of an apartment job, exactly as it happens in the app.</p>
<div class="steps">
<div class="step"><div><h3>Create the project</h3><p>Name the job and record its basic details, and it is added to the calendar and reminders.</p></div></div>
<div class="step"><div><h3>Add the items</h3><p>Materials, labor, transport and waste allowance, with points counted and a price per point.</p></div></div>
<div class="step"><div><h3>Set your margin</h3><p>Choose a cut of the sale price or a markup on cost, and apply a discount if you like.</p></div></div>
<div class="step"><div><h3>Produce the PDF quotation</h3><p>A tidy file that matches your numbers, sent to the client and kept in your reports.</p></div></div>
</div>
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="how.html">See the full walkthrough</a></div>
</div></section>

<section style="background:var(--navy3)"><div class="wrap">
<p class="kicker">From inside the app</p>
<h2>Real screens, not stock images</h2>
<p class="sub">A gallery of the actual 1.0.2 interfaces. Every shot is taken from the app itself.</p>
<div class="shots">
<figure class="shot">{phone_img('projects-list.jpg', 'Projects screen in WorkPilot')}<figcaption>Projects screen</figcaption></figure>
<figure class="shot">{phone_img('pricing.jpg', 'Pricing method in WorkPilot')}<figcaption>Job items and pricing</figcaption></figure>
<figure class="shot">{phone_img('pdf-quote.jpg', 'Final PDF quotation in WorkPilot')}<figcaption>The final quotation</figcaption></figure>
</div>
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="gallery.html">Full gallery</a></div>
</div></section>

<section><div class="wrap">
<p class="kicker">User reviews</p>
<h2>Real experiences, coming soon</h2>
<div class="empty"><b>No published reviews yet</b>The first testing cohort is still being prepared. Any review published here will come from a real user, after WorkPilot's team checks it. No fake reviews, that is a rule.<br><br><a class="btn ghost" href="reviews.html">Share your experience</a></div>
</div></section>

<section style="background:var(--navy3)"><div class="wrap">
<p class="kicker">Blog</p>
<h2>Pricing tips from the workshop floor</h2>
<p class="sub">Specialized articles on pricing electrical work and managing project costs.</p>
<div class="grid g3">
<div class="card post"><div class="tagrow"><span>Pricing</span><span class="soonpill">Soon</span></div><h3>How do you price a point in electrical work?</h3><p>A practical explanation of the point unit and how it is counted in the items.</p></div>
<div class="card post"><div class="tagrow"><span>Accounting</span><span class="soonpill">Soon</span></div><h3>Margin vs markup on cost</h3><p>With a simple numeric example, and why mixing them up loses money.</p></div>
<div class="card post"><div class="tagrow"><span>Tips</span><span class="soonpill">Soon</span></div><h3>Items that get forgotten and eat your profit</h3><p>Transport, waste allowance and small expenses, and how to record them.</p></div>
</div>
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="blog.html">All articles</a></div>
</div></section>

<section><div class="wrap">
<div class="band">
<h2>Ready to price your work right?</h2>
<p class="sub" style="margin-bottom:24px">Download WorkPilot free on your Android phone and work offline from day one.</p>
<a class="btn" href="#download">Download WorkPilot free</a>
</div>
</div></section>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"WorkPilot","operatingSystem":"Android","applicationCategory":"BusinessApplication","inLanguage":"ar","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}},"description":"Arabic app for pricing electrical work and producing professional PDF quotations. Works fully offline."}}
</script>
<script>
(async function () {{
  var REPO = 'Abdoserag20/workpilot-app';
  var el = document.getElementById('wp-dl-count');
  if (!el) return;
  try {{
    var r = await fetch('https://api.github.com/repos/' + REPO + '/releases', {{headers: {{'Accept': 'application/vnd.github+json'}}}});
    if (!r.ok) throw new Error('no releases');
    var rels = await r.json();
    if (!rels.length) throw new Error('no releases yet');
    var total = 0;
    rels.forEach(function (rel) {{ (rel.assets || []).forEach(function (a) {{ total += a.download_count || 0; }}); }});
    el.textContent = total.toLocaleString('en-US');
  }} catch (err) {{
    el.textContent = '—';
  }}
}})();
</script>
'''
page('index.html','index.html','WorkPilot - Price your electrical work right','An Arabic app for electricians and contractors: record items, calculate the real cost, and produce a tidy PDF quotation. Works fully offline.',home_body,'index.html')

# ============ FEATURES ============
features_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">All of this exists in the current build</span>
<h1>WorkPilot features</h1>
<p class="lead">The actual functions of version 1.0.2, with no feature that does not exist or is untested.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
{cards([
 ('calc','Electrical work cost estimating','Build a full estimate for the job before you start, item by item, without paper or memorizing.'),
 ('bolt','Point-based pricing','Switches and sockets are counted with the point system known among electricians, and repeated automatically in items.'),
 ('list','Materials cost','Record every material with its price and quantity, and the app totals the items cost.'),
 ('money','Labor cost','Add your labor charge to each item or to the whole job, so it is in the math from the start.'),
 ('list','Transport and expenses','A separate item for transport and side expenses so they never fall out of the calculation.'),
 ('chart','Waste allowance','The waste percentage is calculated and shown in the cost instead of quietly eating your profit.'),
 ('money','Profit margin','A cut of the sale price (margin) or a percentage on cost (markup), with the difference explained in settings.'),
 ('pdf','Discounts','Apply a discount to the final quote without scrambling the numbers.'),
 ('pdf','Professional PDF quotations','A tidy PDF file matching your on-screen numbers, ready to send or print for the client.'),
 ('chart','Estimated vs actual','Compare estimated and actual cost, and see the difference from recorded costs clearly.'),
 ('list','Project organization','Every job has a project with its data and reports, plus a calendar and reminders.'),
 ('sync','Account, sync and deletion','Sign in with email and password, cloud sync, and the ability to delete your account.'),
])}
<div class="band" style="margin-top:40px">
<h2>Want to see them yourself?</h2>
<p class="sub" style="margin-bottom:24px">Download the app and try every feature on a real job.</p>
<a class="btn" href="index.html#download">Download WorkPilot free</a>
</div>
</div></section>
'''
page('features.html','features.html','WorkPilot features','All actual WorkPilot features in the current version: point pricing, materials, labor, waste allowance, profit margin, discounts, PDF quotes, reports.',features_body,'features.html')

# ============ HOW ============
how_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">A visual step-by-step walkthrough</span>
<h1>How does WorkPilot work?</h1>
<p class="lead">From entering the first item until the final quotation reaches the client. Final shots are taken from the actual 1.0.2 build.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="steps">
<div class="step"><div><h3>Sign in or create an account</h3><p>With your email and password. The app works offline; the account lets you sync your work.</p></div></div>
<div class="step"><div><h3>Create your project</h3><p>Name the job (example: wiring a 3-bedroom apartment) and record its details. It is added to the calendar and reminders.</p></div></div>
<div class="step"><div><h3>Add items and calculate</h3><p>Materials, labor, transport, waste allowance, and points with their count and price. The app keeps the running total.</p></div></div>
<div class="step"><div><h3>Set your margin or discount</h3><p>Choose a cut of the sale price or a markup on cost from settings, and apply a discount if agreed.</p></div></div>
<div class="step"><div><h3>Produce the PDF quotation</h3><p>A tidy file matching your screen, sent to the client or printed. After the job, compare estimated with actual.</p></div></div>
</div>
<div class="band" style="margin-top:40px">
<h2>That simple? That simple.</h2>
<p class="sub" style="margin-bottom:24px">Try it on your next job.</p>
<a class="btn" href="index.html#download">Download WorkPilot free</a>
</div>
</div></section>
'''
page('how.html','how.html','How WorkPilot works','A step-by-step walkthrough of WorkPilot from creating a project to producing a PDF quotation.',how_body,'how.html')

# ============ GALLERY ============
GALLERY = [
 ('home.jpg','Home dashboard'),
 ('sections.jpg','All sections in one place'),
 ('new-project.jpg','Creating a new project'),
 ('projects-list.jpg','Projects list'),
 ('projects-table.jpg','Projects table'),
 ('project-tracking.jpg','Project tracking vs costs'),
 ('pricing.jpg','Pricing method: margin or markup'),
 ('materials.jpg','Materials library'),
 ('quote-view.jpg','Quotation inside the app'),
 ('quote-items.jpg','Quotation items'),
 ('pdf-quote.jpg','Final PDF quotation'),
 ('calc.jpg','Electrical calculation tools'),
 ('finance.jpg','Finance and expenses'),
 ('workers.jpg','Workers management'),
 ('suppliers.jpg','Suppliers'),
 ('purchases.jpg','Purchases'),
 ('work-orders.jpg','Work orders'),
 ('calendar.jpg','Calendar'),
 ('tasks.jpg','Tasks and reminders'),
 ('settings.jpg','Settings'),
]
shots = ''.join(f'<figure class="shot">{phone_img(img, cap)}<figcaption>{cap}</figcaption></figure>' for img, cap in GALLERY)
gallery_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">Real interfaces from version 1.0.2</span>
<h1>App gallery</h1>
<p class="lead">Every shot here is from the actual app. No image may suggest an interface or function that does not exist.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="shots">{shots}</div>
</div></section>
'''
page('gallery.html','gallery.html','WorkPilot app gallery','Real screenshots from the current WorkPilot interfaces.',gallery_body,'gallery.html')

# ============ ABOUT ============
about_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">Our story</span>
<h1>About us</h1>
<p class="lead">WorkPilot was built from inside the workshop, for the electrician and the small contractor.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="legal"><h3>Who we are</h3><p>WorkPilot is an Arabic Android app developed by an Egyptian electrician who knows the problem from the inside: guesswork pricing, forgotten items, and quotations that do not look the part. The app is made for electricians, small contractors and technicians in Egypt and the Gulf.</p></div>
<div class="legal"><h3>Our mission</h3><p>To make pricing electrical work a clear calculation instead of a guess: every item recorded, the real cost in front of you, your margin computed right, and a quotation that reflects your professional work.</p></div>
<div class="legal"><h3>Our vision</h3><p>To become the essential tool in the pocket of every electrician and small contractor in the Arab world, then expand the same idea to other trades once it is proven with electricians.</p></div>
<div class="legal"><h3>Our rules with the user</h3><ul>
<li>We never announce a feature before it exists and is actually tested.</li>
<li>No fake reviews and no made-up user numbers.</li>
<li>The app works fully offline; syncing is your choice.</li>
<li>Your data is yours, and you can delete your account from inside the app.</li>
</ul></div>
</div></section>
'''
page('about.html','about.html','About WorkPilot','Meet WorkPilot: an Arabic app for pricing electrical work, its mission, vision and rules with the user.',about_body,'about.html')

# ============ FAQ ============
faqs = [
 ('What is WorkPilot?','An Arabic Android app for pricing electrical work: it records job items (materials, labor, transport, waste allowance), calculates the real cost and margin, and produces a tidy PDF quotation.'),
 ('Who can use it?','Any electrician, small contractor or technician who wants to price work correctly and organize projects. The app is fully in Arabic and simple to use.'),
 ('How does it help an electrician?','It prevents forgotten items, counts waste allowance and transport inside the cost, and sets the margin right, so the quote you give the client is built on real math, not a guess.'),
 ('Does it suit contractors?','Yes. You can organize multiple projects, compare estimated with actual cost, and export PDF or Excel reports for each job.'),
 ('How is a quotation made?','You create a project, add items and points, set your margin (a cut of the sale price or a markup on cost), and with one tap a PDF quote matching your on-screen numbers comes out.'),
 ('Can it be used without internet?','Yes, the app works fully offline. Your data is saved on your device, and when you are back online you can sync it to your account.'),
 ('Is user data kept safe?','Your data is saved on your device first, and synced to your account if you enable sync. You can delete your account and data from inside the app. Details are on the privacy policy page.'),
 ('Is the app free or paid?','Free for now during launch. If that ever changes, it will be announced clearly in advance.'),
 ('How do I reach support?','Through the contact page on this site, at abdoserag100@gmail.com, or on our social media accounts.'),
]
faq_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">Answers from the current build</span>
<h1>Frequently asked questions</h1>
<p class="lead">Every answer here is verified against the actual 1.0.2 build, with no guessing about privacy or pricing.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)}
</div></section>
'''
page('faq.html','faq.html','WorkPilot FAQ','Answers to common questions about WorkPilot: offline use, data storage, pricing, and making quotations.',faq_body,'faq.html')

# ============ REVIEWS ============
reviews_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">Real reviews only</span>
<h1>User reviews and experiences</h1>
<p class="lead">A fixed rule: no review is published here unless it comes from a real user, after WorkPilot's team approves it.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="empty"><b>No published reviews yet</b>The first testing cohort is still being prepared. If you have tried WorkPilot, share your honest experience in the form below and we will review it before publishing.</div>
<form class="review">
<h3 style="color:#fff;font-size:19px;font-weight:800">Share your experience</h3>
<div class="grid g2">
<div><label>Name (optional)</label><input type="text" placeholder="Your name or nickname"></div>
<div><label>Trade</label><select><option>Electrician</option><option>Contractor</option><option>Technician</option><option>Other</option></select></div>
</div>
<div><label>Your rating</label><div class="stars">★ ★ ★ ★ ★</div></div>
<div><label>Your experience with the app</label><textarea placeholder="Tell us how WorkPilot helped in your work..."></textarea></div>
<button class="btn" type="button">Send your experience</button>
<p class="fineprint">By sending, you agree your review may be published on the site after moderation. No personal data is published beyond what you write yourself. (The form is a design; activation comes in the development phase)</p>
</form>
</div></section>
'''
page('reviews.html','reviews.html','WorkPilot user reviews','Real reviews and experiences from WorkPilot users, with the ability to share yours.',reviews_body,'reviews.html')

# ============ BLOG ============
posts = [
 ('Pricing','How do you price a point in electrical work?','A practical explanation of the point unit (a switch or socket) and how it is priced and repeated in items.'),
 ('Accounting','Margin vs markup on cost','With a simple numeric example: a cut of the sale price versus a percentage on cost, and why mixing them up loses money.'),
 ('Tips','Items that get forgotten and eat your profit','Transport, waste allowance and small expenses, and how to record them in every job.'),
 ('Quotations','3 common quotation mistakes','Forgetting payment terms, not stating the duration, and mixing materials with labor.'),
 ('Project management','How to compare estimated with actual after a job','Why this comparison is the most important step to know your real profit.'),
 ('Tech','Why must your app work offline on site?','Internet at job sites is not guaranteed, and how WorkPilot solves it.'),
]
blog_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">From the workshop floor</span>
<h1>Blog</h1>
<p class="lead">Specialized articles on electrical work, pricing and project cost management. Publishing starts with the site's launch.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="grid g3">
{''.join(f'<div class="card post"><div class="tagrow"><span>{t}</span><span class="soonpill">Soon</span></div><h3>{h}</h3><p>{p}</p></div>' for t,h,p in posts)}
</div>
</div></section>
'''
page('blog.html','blog.html','WorkPilot blog','Specialized articles on pricing electrical work, project cost management, and tips for technicians and contractors.',blog_body,'blog.html')

# ============ CONTACT ============
contact_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">Fast replies</span>
<h1>Contact us</h1>
<p class="lead">A question, a suggestion, or a complaint? Send it and we will reply.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="grid g2" style="align-items:start">
<form class="contact" style="margin-top:0" id="wp-contact">
<div><label>Name</label><input type="text" name="name" required placeholder="Your name"></div>
<div><label>Phone or email</label><input type="text" name="contact" required placeholder="So we can reply to you"></div>
<div><label>Your message</label><textarea name="message" required placeholder="Write your question, suggestion or complaint..."></textarea></div>
<div class="h-captcha" data-captcha="true"></div>
<button class="btn" type="submit" id="wp-contact-btn">Send the message</button>
<p id="wp-contact-status" class="fineprint" role="status"></p>
<p class="fineprint">Messages reach WorkPilot's team directly at the official email. Your data is only used to reply to you and is never shared with anyone.</p>
</form>
<script src="https://web3forms.com/client/script.js" async defer></script>
<script>
document.getElementById('wp-contact').addEventListener('submit', async function (e) {{
  e.preventDefault();
  var st = document.getElementById('wp-contact-status');
  var btn = document.getElementById('wp-contact-btn');
  btn.disabled = true; st.textContent = 'Sending...';
  var data = {{
    access_key: '5b66b977-0e0f-4ee6-9cd1-35c536ab756a',
    subject: 'New contact form message - WorkPilot site (EN)',
    from_name: 'WorkPilot Contact Form',
    botcheck: false,
    name: this.name.value,
    contact: this.contact.value,
    message: this.message.value
  }};
  var cap = document.querySelector('[name=h-captcha-response]');
  if (cap && cap.value) data['h-captcha-response'] = cap.value;
  try {{
    var r = await fetch('https://api.web3forms.com/submit', {{
      method: 'POST',
      headers: {{'Content-Type': 'application/json', 'Accept': 'application/json'}},
      body: JSON.stringify(data)
    }});
    var j = await r.json();
    if (j.success) {{
      st.textContent = 'Done, your message arrived. We will reply as soon as possible.';
      this.reset();
    }} else {{
      st.textContent = 'Something went wrong sending. Try again or email us directly.';
    }}
  }} catch (err) {{
    st.textContent = 'Sending needs internet. Try again or email us directly.';
  }}
  btn.disabled = false;
}});
</script>
<div>
<div class="legal"><h3>Official email</h3><p>abdoserag100@gmail.com</p></div>
<div class="legal"><h3>Our official accounts</h3>
<p>TikTok: tiktok.com/@work.pilot2<br>Instagram: instagram.com/workpilot.app<br>Facebook: the WorkPilot ورك بايلوت page<br>Telegram: the WorkPilot channel (soon)<br>YouTube: <a href="https://youtube.com/@pyramidthefourth5688" target="_blank" rel="noopener">Kahraba Pyramid channel</a> — educational content in the field with its own identity, separate from the app</p></div>
<div class="legal"><h3>A suggestion or complaint?</h3><p>The same form receives suggestions and complaints, and every message is reviewed personally.</p></div>
</div>
</div>
</div></section>
'''
page('contact.html','contact.html','Contact WorkPilot','Reach the WorkPilot team: message form, official email, and official account links.',contact_body,'contact.html')

# ============ PRIVACY ============
privacy_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">Draft for review before publishing</span>
<h1>Privacy policy</h1>
<p class="lead">In simple, clear language, with no legal claims we have not verified.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="legal"><h3>Data the app stores</h3><p>Your projects, items and numbers are saved on your device first (a local database). If you create an account, a copy is synced to it so you can restore it from any device.</p></div>
<div class="legal"><h3>Account data</h3><p>When creating an account we ask for an email and a password. The email is verified and used to recover the account. Your phone number is optional and used only for contact.</p></div>
<div class="legal"><h3>We do not sell your data</h3><p>We do not sell or share your personal data with any third party for advertising purposes.</p></div>
<div class="legal"><h3>Account deletion</h3><p>You can delete your account and your data from inside the app at any time.</p></div>
<div class="legal"><h3>Site data</h3><p>The site collects no personal data except what you send yourself in the contact form or the reviews form, and it is used only to reply to you or to publish your review with your approval. Messages are delivered through Web3Forms, which keeps them for 30 days then deletes them automatically.</p></div>
<div class="legal"><h3>Contact</h3><p>Any request about your data can be sent to abdoserag100@gmail.com.</p></div>
</div></section>
'''
page('privacy.html','privacy.html','WorkPilot privacy policy','WorkPilot privacy policy: what data is stored, how it is used, and how to delete your account.',privacy_body,'privacy.html')

# ============ TERMS ============
terms_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">Draft for review before publishing</span>
<h1>Terms of use</h1>
<p class="lead">Simple, fair rules for using the app and the site.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="legal"><h3>The app's purpose</h3><p>WorkPilot is a helper tool for pricing electrical work, preparing quotations and organizing projects. The final numbers and the responsibility for the quote given to the client belong to the user.</p></div>
<div class="legal"><h3>Acceptable use</h3><p>The app and site are for lawful purposes only. Tampering with the app or impersonating WorkPilot's team is forbidden.</p></div>
<div class="legal"><h3>Official distribution</h3><p>Download the app only from the official links on this site or our verified accounts. Redistributing the app under a different name is forbidden.</p></div>
<div class="legal"><h3>Published content</h3><p>User reviews are moderated before publishing, and we only publish real reviews with their owners' approval.</p></div>
<div class="legal"><h3>Changes</h3><p>These terms may be updated as the app evolves, and any important change will be announced on the site.</p></div>
</div></section>
'''
page('terms.html','terms.html','WorkPilot terms of use','Terms of use for the WorkPilot app and website.',terms_body,'terms.html')

print('ALL EN PAGES BUILT')
