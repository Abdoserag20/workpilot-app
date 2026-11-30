#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Arabic site builder. Content lives in content/ar.yml - edit via /admin/ (Sveltia CMS) or by hand.
import os, yaml

import re as _re, html as _html
def md(text):
    """Owner-edited markdown subset -> safe HTML. Escapes everything first,
    then applies **bold**, *italic*, [text](https://link), newline -> <br>."""
    t = _html.escape(text or '')
    t = _re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = _re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
    t = _re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    return t.replace('\n', '<br>')
D = os.path.dirname(os.path.abspath(__file__))
# Set to the final public origin before deploy; used for canonical/hreflang/sitemap.
SITE_URL = 'https://abdoserag20.github.io/workpilot-app'
C = yaml.safe_load(open(os.path.join(D, 'content', 'ar.yml'), encoding='utf-8'))

FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&display=swap" rel="stylesheet">'

NAV = [
    ('index.html','الرئيسية'),('features.html','المميزات'),('how.html','كيف يعمل'),
    ('gallery.html','المعرض'),('about.html','من نحن'),('faq.html','الأسئلة الشائعة'),
    ('reviews.html','آراء المستخدمين'),('blog.html','المدونة'),('contact.html','تواصل معنا'),
]

SOCIAL = '''<div class="social">
<a href="https://www.tiktok.com/@work.pilot2" aria-label="تيك توك"><svg viewBox="0 0 24 24"><path d="M19.6 5.8a5.1 5.1 0 0 1-3.4-4.1V1h-3.6v13.7a2.9 2.9 0 1 1-2-2.7V8.3a6.5 6.5 0 1 0 5.6 6.4V7.7a8.6 8.6 0 0 0 4.9 1.5V5.6c-.5 0-1 .1-1.5.2z"/></svg></a>
<a href="https://www.instagram.com/workpilot.app/" aria-label="إنستجرام"><svg viewBox="0 0 24 24"><path d="M12 2.2c3.2 0 3.6 0 4.9.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.9.1-3.2 0-3.6 0-4.8-.1-3.3-.1-4.8-1.7-4.9-4.9-.1-1.3-.1-1.6-.1-4.8s0-3.6.1-4.8C2.4 4 4 2.4 7.2 2.3c1.2-.1 1.6-.1 4.8-.1zM12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zm5.2-9.4a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/></svg></a>
<a href="https://www.facebook.com/profile.php?id=61596721095571" aria-label="فيسبوك"><svg viewBox="0 0 24 24"><path d="M13.5 22v-8.2h2.8l.4-3.2h-3.2V8.5c0-.9.3-1.6 1.6-1.6h1.7V4.1c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.3H7.3v3.2h2.8V22h3.4z"/></svg></a>
</div>'''

def header(active):
    links = ''.join(f'<a href="{h}" class="{"on" if h==active else ""}"{"aria-current=page" if h==active else ""}>{t}</a>' for h,t in NAV)
    return f'''<a class="skip" href="#main">تخطَّ إلى المحتوى</a><header><nav class="nav" aria-label="التنقل الرئيسي">
<a class="brand" href="index.html"><img src="assets/logo.png" alt="شعار WorkPilot"><span>WorkPilot<small>ورك بايلوت</small></span></a>
<div class="navlinks">{links}</div>
<a class="langsw" href="en/{active}" hreflang="en" lang="en">EN</a>
<a class="nav-cta" href="index.html#download">حمّل التطبيق</a>
</nav></header>'''

def footer():
    return f'''<footer><div class="wrap"><div class="fgrid">
<div><a class="brand" href="index.html"><img src="assets/logo.png" alt="شعار WorkPilot"><span>WorkPilot<small>ورك بايلوت</small></span></a>
<p style="color:var(--ink2);font-size:14px;margin-top:10px">تطبيق عربي لتسعير الأعمال الكهربائية وإخراج عروض أسعار احترافية. مصر والخليج.</p>{SOCIAL}</div>
<div><h4>الموقع</h4><a href="features.html">المميزات</a><a href="how.html">كيف يعمل</a><a href="gallery.html">معرض التطبيق</a><a href="blog.html">المدونة</a></div>
<div><h4>الدعم</h4><a href="faq.html">الأسئلة الشائعة</a><a href="reviews.html">آراء المستخدمين</a><a href="contact.html">تواصل معنا</a></div>
<div><h4>قانوني</h4><a href="privacy.html">سياسة الخصوصية</a><a href="terms.html">شروط الاستخدام</a></div>
</div><p class="copy">WorkPilot ورك بايلوت · كل الحقوق محفوظة · للتواصل: abdoserag100@gmail.com</p>
</div></footer>'''

def page(fname, title, desc, body, active):
    html = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE_URL}/{fname}">
<link rel="alternate" hreflang="ar" href="{SITE_URL}/{fname}">
<link rel="alternate" hreflang="en" href="{SITE_URL}/en/{fname}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE_URL}/{fname}">
<meta property="og:image" content="assets/logo.png">
<meta name="twitter:card" content="summary">
{FONT}
<link rel="stylesheet" href="style.css">
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>'''
    open(os.path.join(D, fname), 'w', encoding='utf-8').write(html)
    print('wrote', fname)

PAGES = ['index.html','features.html','how.html','gallery.html','about.html','faq.html','reviews.html','blog.html','contact.html','privacy.html','terms.html']

def write_seo_files():
    urls = ''
    for p in PAGES:
        urls += f'  <url><loc>{SITE_URL}/{p}</loc></url>\n'
        urls += f'  <url><loc>{SITE_URL}/en/{p}</loc></url>\n'
    open(os.path.join(D, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    open(os.path.join(D, 'robots.txt'), 'w', encoding='utf-8').write(
        'User-agent: *\nAllow: /\nSitemap: ' + SITE_URL + '/sitemap.xml\n')
    print('wrote sitemap.xml robots.txt')

def phone_img(src, alt, lazy=True):
    src = src.split('/')[-1]
    ld = ' loading="lazy"' if lazy else ''
    return f'<div class="phone shot-img"><img src="assets/screenshots/{src}" alt="{alt}"{ld}></div>'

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
    out = ''.join(f'<div class="card"><div class="icon">{I[i["icon"]]}</div><h3>{i["title"]}</h3><p>{i["text"]}</p></div>' for i in items)
    return f'<div class="grid {cols}">{out}</div>'

def steps(items):
    return '\n'.join(f'<div class="step"><div><h3>{s["title"]}</h3><p>{s["text"]}</p></div></div>' for s in items)

def posts(items, pill):
    return '\n'.join(f'<div class="card post"><div class="tagrow"><span>{p["tag"]}</span><span class="soonpill">{pill}</span></div><h3>{p["title"]}</h3><p>{p["text"]}</p></div>' for p in items)

def legal_blocks(items):
    out = []
    for b in items:
        if b.get('list'):
            lis = '\n'.join(f'<li>{x}</li>' for x in b['list'])
            out.append(f'<div class="legal"><h3>{b["title"]}</h3><ul>\n{lis}\n</ul></div>')
        else:
            out.append(f'<div class="legal"><h3>{b["title"]}</h3><p>{b["text"]}</p></div>')
    return '\n'.join(out)

# ============ HOME ============
h = C['home']
PHONE = phone_img('home.jpg', h['hero_alt'], lazy=False)
shots_home = '\n'.join(f'<figure class="shot">{phone_img(s["img"], s["alt"])}<figcaption>{s["caption"]}</figcaption></figure>' for s in h['shots'])
home_body = f'''
<div class="hero"><div class="wrap">
<div>
<span class="badge">{h['badge']}</span>
<h1>{md(h['title_md'])}</h1>
<p class="lead">{md(h['lead_md'])}</p>
<div class="cta-row" id="download">
<a class="btn" id="wp-dl-btn" href="https://github.com/Abdoserag20/workpilot-app/releases/latest" target="_blank" rel="noopener">{h['cta_download']}</a>
<a class="btn ghost" href="features.html">{h['cta_features']}</a>
</div>
<div class="mini"><span><i class="dot"></i>{h['mini1']}</span><span><i class="dot"></i>{h['mini2']}</span><span><i class="dot"></i>{h['mini3']}</span></div>
</div>
{PHONE}
</div></div>

<div class="strip"><div class="wrap">
<div class="stat"><b id="wp-dl-count">…</b><span>{h['stat1_label']}</span><span class="note">{h['stat1_note']}</span></div>
<div class="stat"><b>{h['stat2_value']}</b><span>{h['stat2_label']}</span><span class="note">{h['stat2_note']}</span></div>
<div class="stat"><b>{h['stat3_value']}</b><span>{h['stat3_label']}</span><span class="note">{h['stat3_note']}</span></div>
</div></div>

<section><div class="wrap">
<p class="kicker">{h['problem_kicker']}</p>
<h2>{h['problem_title']}</h2>
<p class="sub">{h['problem_sub']}</p>
{cards(h['problem_cards'])}
</div></section>

<section style="background:var(--navy3)"><div class="wrap">
<p class="kicker">{h['solution_kicker']}</p>
<h2>{h['solution_title']}</h2>
<p class="sub">{h['solution_sub']}</p>
{cards(h['solution_cards'])}
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="features.html">{h['solution_link']}</a></div>
</div></section>

<section><div class="wrap">
<p class="kicker">{h['steps_kicker']}</p>
<h2>{h['steps_title']}</h2>
<p class="sub">{h['steps_sub']}</p>
<div class="steps">
{steps(h['steps'])}
</div>
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="how.html">{h['steps_link']}</a></div>
</div></section>

<section style="background:var(--navy3)"><div class="wrap">
<p class="kicker">{h['shots_kicker']}</p>
<h2>{h['shots_title']}</h2>
<p class="sub">{h['shots_sub']}</p>
<div class="shots">
{shots_home}
</div>
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="gallery.html">{h['shots_link']}</a></div>
</div></section>

<section><div class="wrap">
<p class="kicker">{h['reviews_kicker']}</p>
<h2>{h['reviews_title']}</h2>
<div class="empty"><b>{h['reviews_empty_b']}</b>{h['reviews_empty_text']}<br><br><a class="btn ghost" href="reviews.html">{h['reviews_link']}</a></div>
</div></section>

<section style="background:var(--navy3)"><div class="wrap">
<p class="kicker">{h['blog_kicker']}</p>
<h2>{h['blog_title']}</h2>
<p class="sub">{h['blog_sub']}</p>
<div class="grid g3">
{posts(h['blog_posts'], h['soon_pill'])}
</div>
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="blog.html">{h['blog_link']}</a></div>
</div></section>

<section><div class="wrap">
<div class="band">
<h2>{h['band_title']}</h2>
<p class="sub" style="margin-bottom:24px">{h['band_sub']}</p>
<a class="btn" href="#download">{h['band_btn']}</a>
</div>
</div></section>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"WorkPilot ورك بايلوت","operatingSystem":"Android","applicationCategory":"BusinessApplication","inLanguage":"ar","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}},"description":"{h['schema_desc']}"}}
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
    el.textContent = total.toLocaleString('ar-EG');
  }} catch (err) {{
    el.textContent = '—';
  }}
}})();
</script>
'''

page('index.html',h['meta_title'],h['meta_desc'],home_body,'index.html')

# ============ FEATURES ============
c = C['features']
features_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
{cards(c['cards'])}
<div class="band" style="margin-top:40px">
<h2>{c['band_title']}</h2>
<p class="sub" style="margin-bottom:24px">{c['band_sub']}</p>
<a class="btn" href="index.html#download">{c['band_btn']}</a>
</div>
</div></section>
'''
page('features.html',c['meta_title'],c['meta_desc'],features_body,'features.html')

# ============ HOW ============
c = C['how']
how_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="steps">
{steps(c['steps'])}
</div>
<div class="band" style="margin-top:40px">
<h2>{c['band_title']}</h2>
<p class="sub" style="margin-bottom:24px">{c['band_sub']}</p>
<a class="btn" href="index.html#download">{c['band_btn']}</a>
</div>
</div></section>
'''
page('how.html',c['meta_title'],c['meta_desc'],how_body,'how.html')

# ============ GALLERY ============
c = C['gallery']
shots = ''.join(f'<figure class="shot">{phone_img(g["img"], g["caption"])}<figcaption>{g["caption"]}</figcaption></figure>' for g in c['items'])
gallery_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="shots">{shots}</div>
</div></section>
'''
page('gallery.html',c['meta_title'],c['meta_desc'],gallery_body,'gallery.html')

# ============ ABOUT ============
c = C['about']
about_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
{legal_blocks(c['blocks'])}
</div></section>
'''
page('about.html',c['meta_title'],c['meta_desc'],about_body,'about.html')

# ============ FAQ ============
c = C['faq']
faq_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
{''.join(f'<details><summary>{i["q"]}</summary><p>{i["a"]}</p></details>' for i in c['items'])}
</div></section>
'''
page('faq.html',c['meta_title'],c['meta_desc'],faq_body,'faq.html')

# ============ REVIEWS ============
c = C['reviews']
job_opts = ''.join(f'<option>{o}</option>' for o in c['job_opts'])
reviews_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="empty"><b>{c['empty_b']}</b>{c['empty_text']}</div>
<form class="review">
<h3 style="color:#fff;font-size:19px;font-weight:800">{c['form_title']}</h3>
<div class="grid g2">
<div><label>{c['lbl_name']}</label><input type="text" placeholder="{c['ph_name']}"></div>
<div><label>{c['lbl_job']}</label><select>{job_opts}</select></div>
</div>
<div><label>{c['lbl_rating']}</label><div class="stars">★ ★ ★ ★ ★</div></div>
<div><label>{c['lbl_exp']}</label><textarea placeholder="{c['ph_exp']}"></textarea></div>
<button class="btn" type="button">{c['send_btn']}</button>
<p class="fineprint">{c['fineprint']}</p>
</form>
</div></section>
'''
page('reviews.html',c['meta_title'],c['meta_desc'],reviews_body,'reviews.html')

# ============ BLOG ============
c = C['blog']
blog_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="grid g3">
{''.join(f'<div class="card post"><div class="tagrow"><span>{p["tag"]}</span><span class="soonpill">{c["soon_pill"]}</span></div><h3>{p["title"]}</h3><p>{p["text"]}</p></div>' for p in c['posts'])}
</div>
</div></section>
'''
page('blog.html',c['meta_title'],c['meta_desc'],blog_body,'blog.html')

# ============ CONTACT ============
c = C['contact']
contact_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="grid g2" style="align-items:start">
<form class="contact" style="margin-top:0" id="wp-contact">
<div><label>{c['lbl_name']}</label><input type="text" name="name" required placeholder="{c['ph_name']}"></div>
<div><label>{c['lbl_contact']}</label><input type="text" name="contact" required placeholder="{c['ph_contact']}"></div>
<div><label>{c['lbl_msg']}</label><textarea name="message" required placeholder="{c['ph_msg']}"></textarea></div>
<div class="h-captcha" data-captcha="true"></div>
<button class="btn" type="submit" id="wp-contact-btn">{c['send_btn']}</button>
<p id="wp-contact-status" class="fineprint" role="status"></p>
<p class="fineprint">{c['form_fineprint']}</p>
</form>
<script src="https://web3forms.com/client/script.js" async defer></script>
<script>
document.getElementById('wp-contact').addEventListener('submit', async function (e) {{
  e.preventDefault();
  var st = document.getElementById('wp-contact-status');
  var btn = document.getElementById('wp-contact-btn');
  btn.disabled = true; st.textContent = '{c['sending_text']}';
  var data = {{
    access_key: '5b66b977-0e0f-4ee6-9cd1-35c536ab756a',
    subject: 'رسالة جديدة من نموذج تواصل موقع WorkPilot',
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
      st.textContent = '{c['success_text']}';
      this.reset();
    }} else {{
      st.textContent = '{c['error_text']}';
    }}
  }} catch (err) {{
    st.textContent = '{c['offline_text']}';
  }}
  btn.disabled = false;
}});
</script>
<div>
<div class="legal"><h3>{c['box1_title']}</h3><p>{c['box1_text']}</p></div>
<div class="legal"><h3>{c['box2_title']}</h3>
<p>{md(c['box2_md'])}</p></div>
<div class="legal"><h3>{c['box3_title']}</h3><p>{c['box3_text']}</p></div>
</div>
</div>
</div></section>
'''
page('contact.html',c['meta_title'],c['meta_desc'],contact_body,'contact.html')

# ============ PRIVACY ============
c = C['privacy']
privacy_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
{legal_blocks(c['blocks'])}
</div></section>
'''
page('privacy.html',c['meta_title'],c['meta_desc'],privacy_body,'privacy.html')

# ============ TERMS ============
c = C['terms']
terms_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">{c['badge']}</span>
<h1>{c['title']}</h1>
<p class="lead">{c['lead']}</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
{legal_blocks(c['blocks'])}
</div></section>
'''
page('terms.html',c['meta_title'],c['meta_desc'],terms_body,'terms.html')

write_seo_files()
print('ALL PAGES BUILT')
