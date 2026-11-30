#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
D = os.path.dirname(os.path.abspath(__file__))
# Set to the final public origin before deploy; used for canonical/hreflang/sitemap.
SITE_URL = 'https://abdoserag20.github.io/workpilot-app'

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
    ld = ' loading="lazy"' if lazy else ''
    return f'<div class="phone shot-img"><img src="assets/screenshots/{src}" alt="{alt}"{ld}></div>'

PHONE = phone_img('home.jpg', 'الشاشة الرئيسية لتطبيق WorkPilot من الإصدار 1.0.2', lazy=False)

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
<span class="badge">تطبيق عربي للكهربائيين والمقاولين</span>
<h1>سعّر شغلك <em>صح</em>،<br>من أول مرة</h1>
<p class="lead">ورك بايلوت بيسجّل بنود شغلانتك (خامات، مصنعية، مواصلات، هالك)، بيحسبلك التكلفة الحقيقية والهامش، وبيطلعلك <b>عرض سعر PDF</b> منظم تقدمه للعميل بثقة. شغال <b>أوفلاين بالكامل</b>، وبياناتك متزامنة على حسابك.</p>
<div class="cta-row" id="download">
<a class="btn" id="wp-dl-btn" href="https://github.com/Abdoserag20/workpilot-app/releases/latest" target="_blank" rel="noopener">حمّل WorkPilot مجانًا</a>
<a class="btn ghost" href="features.html">اكتشف المميزات</a>
</div>
<div class="mini"><span><i class="dot"></i>أندرويد</span><span><i class="dot"></i>يعمل بدون إنترنت</span><span><i class="dot"></i>مجاني حاليًا</span></div>
</div>
{PHONE}
</div></div>

<div class="strip"><div class="wrap">
<div class="stat"><b id="wp-dl-count">…</b><span>تحميل للتطبيق</span><span class="note">عداد حقيقي من سجل التحميلات الرسمي (GitHub Releases)، بيحسب مرات التحميل مش عدد المستخدمين</span></div>
<div class="stat"><b>1.0.2</b><span>الإصدار الحالي</span><span class="note">أندرويد، تثبيت مباشر APK</span></div>
<div class="stat"><b>100%</b><span>يعمل أوفلاين</span><span class="note">المزامنة اختيارية عند توفر النت</span></div>
</div></div>

<section><div class="wrap">
<p class="kicker">المشكلة</p>
<h2>الورقة بتضيع، والحسابات بتتلخبط</h2>
<p class="sub">أي كهربائي بيسعّر على ورقة أو في دماغه بيعرف اللحظة اللي بيكتشف فيها إن بند نساه أكل ربح الشغلانة كلها.</p>
{cards([
 ('list','بنود بتتنسى','المواصلات والهالك والمصاريف الصغيرة بتتهمش في زحمة الشغل، وهي اللي بتاكل الربح.'),
 ('money','الهامش بيتخمن','نسبة من سعر البيع ولا إضافة على التكلفة؟ الخلط بينهم بيخسّر أو بيطرد العميل.'),
 ('pdf','عرض السعر مش شيك','عرض مكتوب بإيد على ورق بيضعف موقفك قدام العميل، حتى لو شغلك ممتاز.'),
])}
</div></section>

<section style="background:var(--navy3)"><div class="wrap">
<p class="kicker">الحل</p>
<h2>WorkPilot بيظبط الحسبة من أول بند</h2>
<p class="sub">كل اللي في النسخة الحالية 1.0.2، من غير أي وعود لميزات لسه مش موجودة.</p>
{cards([
 ('calc','تسعير بالنقطة','احسب المفاتيح والبرايز بنظام النقطة المتعارف عليه، مع تكرار البنود بسهولة.'),
 ('list','كل البنود في مكان واحد','خامات، مصنعية، مواصلات، وهالك. سجّلها مرة واحدة ومحدش ينسى بند.'),
 ('money','هامشك مضبوط','حدد نسبتك من سعر البيع أو كإضافة على التكلفة، والتطبيق بيوضحلك الفرق بينهم.'),
 ('pdf','عرض سعر PDF','اطلع عرض منظم بصيغة PDF مطابق لحساباتك على الشاشة، جاهز يتبعت للعميل.'),
 ('chart','تقديري مقابل فعلي','قارن التكلفة التقديرية بالفعلية وشوف فرق السعر عن التكاليف المسجلة بصراحة.'),
 ('sync','حساب ومزامنة','شغلك محفوظ على موبايلك ومتزامن على حسابك، مع تقويم وتذكيرات لمشاريعك.'),
])}
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="features.html">كل المميزات بالتفصيل</a></div>
</div></section>

<section><div class="wrap">
<p class="kicker">طريقة العمل</p>
<h2>من أول بند لحد عرض السعر في 4 خطوات</h2>
<p class="sub">مثال عملي على شغلانة شقة، زي ما بيحصل في التطبيق بالظبط.</p>
<div class="steps">
<div class="step"><div><h3>أنشئ المشروع</h3><p>سمّ الشغلانة وسجل بياناتها الأساسية، والمشروع يتضاف للتقويم والتذكيرات.</p></div></div>
<div class="step"><div><h3>أضف البنود</h3><p>خامات ومصنعية ومواصلات وهالك، والنقاط بالعدد وسعر النقطة.</p></div></div>
<div class="step"><div><h3>حدد هامشك</h3><p>اختار نسبة من سعر البيع أو إضافة على التكلفة، وطبّق خصم لو حبيت.</p></div></div>
<div class="step"><div><h3>اطلع عرض السعر PDF</h3><p>ملف منظم مطابق لحساباتك، تبعته للعميل وتحفظه في تقاريرك.</p></div></div>
</div>
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="how.html">شوف الشرح المرئي كامل</a></div>
</div></section>

<section style="background:var(--navy3)"><div class="wrap">
<p class="kicker">من قلب التطبيق</p>
<h2>لقطات حقيقية، مش صور دعائية</h2>
<p class="sub">معرض الواجهات الفعلية لنسخة 1.0.2. كل لقطة مأخوذة من التطبيق نفسه.</p>
<div class="shots">
<figure class="shot">{phone_img('projects-list.jpg', 'شاشة المشاريع في WorkPilot')}<figcaption>شاشة المشاريع</figcaption></figure>
<figure class="shot">{phone_img('pricing.jpg', 'شاشة طريقة التسعير في WorkPilot')}<figcaption>بنود الشغلانة والتسعير</figcaption></figure>
<figure class="shot">{phone_img('pdf-quote.jpg', 'عرض السعر النهائي PDF في WorkPilot')}<figcaption>عرض السعر النهائي</figcaption></figure>
</div>
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="gallery.html">المعرض الكامل</a></div>
</div></section>

<section><div class="wrap">
<p class="kicker">آراء المستخدمين</p>
<h2>تجارب حقيقية، قريبًا</h2>
<div class="empty"><b>لسه مفيش تقييمات منشورة</b>أول دفعة تجربة لسه بتجهز. أي رأي بينشر هنا هيكون من مستخدم حقيقي، وبعد مراجعة إدارة WorkPilot. مفيش تقييمات وهمية، دي قاعدة.<br><br><a class="btn ghost" href="reviews.html">شارك تجربتك</a></div>
</div></section>

<section style="background:var(--navy3)"><div class="wrap">
<p class="kicker">المدونة</p>
<h2>نصايح تسعير من أرض الورشة</h2>
<p class="sub">مقالات متخصصة في تسعير الأعمال الكهربائية وإدارة تكاليف المشاريع.</p>
<div class="grid g3">
<div class="card post"><div class="tagrow"><span>تسعير</span><span class="soonpill">قريبًا</span></div><h3>إزاي تسعّر النقطة في شغل الكهرباء؟</h3><p>شرح عملي لوحدة النقطة وإزاي بتتحسب في البنود.</p></div>
<div class="card post"><div class="tagrow"><span>حسابات</span><span class="soonpill">قريبًا</span></div><h3>الفرق بين الهامش والإضافة على التكلفة</h3><p>بمثال رقمي بسيط، وليه الخلط بينهم بيخسّر.</p></div>
<div class="card post"><div class="tagrow"><span>نصايح</span><span class="soonpill">قريبًا</span></div><h3>بنود بتتنسى في التسعير وتاكل ربحك</h3><p>المواصلات والهالك والمصاريف الصغيرة، وإزاي تسجلها.</p></div>
</div>
<div style="text-align:center;margin-top:26px"><a class="btn ghost" href="blog.html">كل المقالات</a></div>
</div></section>

<section><div class="wrap">
<div class="band">
<h2>جاهز تسعّر شغلك صح؟</h2>
<p class="sub" style="margin-bottom:24px">حمّل WorkPilot مجانًا على موبايلك الأندرويد، واشتغل أوفلاين من أول يوم.</p>
<a class="btn" href="#download">حمّل WorkPilot مجانًا</a>
</div>
</div></section>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"WorkPilot ورك بايلوت","operatingSystem":"Android","applicationCategory":"BusinessApplication","inLanguage":"ar","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}},"description":"تطبيق عربي لتسعير الأعمال الكهربائية وإخراج عروض أسعار PDF احترافية. يعمل أوفلاين بالكامل."}}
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

page('index.html','WorkPilot | ورك بايلوت - سعّر شغل الكهرباء صح','تطبيق عربي للكهربائيين والمقاولين: سجّل البنود، احسب التكلفة الحقيقية، واطلع عرض سعر PDF منظم. يعمل أوفلاين بالكامل.',home_body,'index.html')

# ============ FEATURES ============
features_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">كل ده موجود في النسخة الحالية</span>
<h1>مميزات WorkPilot</h1>
<p class="lead">الوظائف الفعلية لإصدار 1.0.2، بدون أي ميزة غير موجودة أو غير مختبرة.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
{cards([
 ('calc','تقدير تكاليف الأعمال الكهربائية','أنشئ تقديرًا كاملًا للشغلانة قبل ما تبدأ، بند ببند، من غير ورق ولا حفظ.'),
 ('bolt','تسعير بالنقطة','المفاتيح والبرايز بتتحسب بنظام النقطة المعروف بين الكهربائية، وتتكرر في البنود تلقائيًا.'),
 ('list','حساب تكلفة الخامات','سجّل كل خامة بسعرها وكميتها، والتطبيق يجمع التكلفة الكلية للبنود.'),
 ('money','تكلفة المصنعية','أضف مصنعيتك على كل بند أو على الشغلانة، فتدخل في الحساب من الأول.'),
 ('list','المواصلات والمصاريف','بند مستقل للمواصلات والمصاريف الجانبية عشان متضيعش من الحسبة.'),
 ('chart','احتساب الهالك','نسبة الهالك بتتحسب وتبان في التكلفة، بدل ما تتاكل من ربحك في الآخر.'),
 ('money','تحديد هامش الربح','نسبة من سعر البيع (هامش) أو نسبة على التكلفة (إضافة)، والفرق بينهم موضح في الإعدادات.'),
 ('pdf','تطبيق الخصومات','طبّق خصمًا على العرض النهائي من غير ما الحسابات تتلخبط.'),
 ('pdf','عروض أسعار PDF احترافية','ملف PDF منظم مطابق لحساباتك على الشاشة، جاهز يتبعت للعميل أو يتطبع.'),
 ('chart','تقديري مقابل فعلي','قارن التكلفة التقديرية بالفعلية، وشوف "فرق السعر عن التكاليف المسجلة" بوضوح.'),
 ('list','تنظيم المشاريع','كل شغلانة ليها مشروع وبياناتها وتقاريرها، مع تقويم وتذكيرات.'),
 ('sync','حساب ومزامنة وحذف','دخول بالإيميل وكلمة السر، مزامنة سحابية، وإمكانية حذف الحساب.'),
])}
<div class="band" style="margin-top:40px">
<h2>عايز تشوفهم بعينك؟</h2>
<p class="sub" style="margin-bottom:24px">حمّل التطبيق وجرّب كل ميزة على شغلانة حقيقية.</p>
<a class="btn" href="index.html#download">حمّل WorkPilot مجانًا</a>
</div>
</div></section>
'''
page('features.html','مميزات WorkPilot | ورك بايلوت','كل مميزات تطبيق WorkPilot الفعلية في الإصدار الحالي: تسعير بالنقطة، خامات، مصنعية، هالك، هامش ربح، خصومات، عروض PDF، تقارير.',features_body,'features.html')

# ============ HOW ============
how_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">شرح مرئي خطوة بخطوة</span>
<h1>كيف يعمل WorkPilot؟</h1>
<p class="lead">من إدخال أول بند لحد ما عرض السعر النهائي يوصل للعميل. اللقطات النهائية تتاخد من نسخة 1.0.2 الفعلية.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="steps">
<div class="step"><div><h3>سجّل دخولك أو اعمل حساب</h3><p>بالإيميل وكلمة السر. التطبيق يشتغل أوفلاين، والحساب بيخليك تزامن شغلك.</p></div></div>
<div class="step"><div><h3>أنشئ مشروعك</h3><p>سمّ الشغلانة (مثال: تأسيس كهرباء شقة 3 غرف) وسجل بياناتها. المشروع بينضاف للتقويم والتذكيرات.</p></div></div>
<div class="step"><div><h3>أضف البنود واحسب</h3><p>خامات، مصنعية، مواصلات، هالك، والنقاط بعددها وسعر النقطة. التطبيق يحسب التكلفة الكلية أول بأول.</p></div></div>
<div class="step"><div><h3>حدد هامشك أو خصمك</h3><p>اختار نسبة من سعر البيع أو إضافة على التكلفة من الإعدادات، وطبّق خصم لو فيه اتفاق.</p></div></div>
<div class="step"><div><h3>اطلع عرض السعر PDF</h3><p>ملف منظم مطابق لشاشتك، ابعته للعميل أو اطبعه. وبعد الشغل، قارن التقديري بالفعلي وشوف الفرق.</p></div></div>
</div>
<div class="band" style="margin-top:40px">
<h2>بسيطة كده؟ بسيطة كده.</h2>
<p class="sub" style="margin-bottom:24px">جرّبها على شغلانتك الجاية.</p>
<a class="btn" href="index.html#download">حمّل WorkPilot مجانًا</a>
</div>
</div></section>
'''
page('how.html','كيف يعمل WorkPilot | ورك بايلوت','شرح خطوة بخطوة لاستخدام تطبيق WorkPilot من إنشاء المشروع حتى إخراج عرض السعر PDF.',how_body,'how.html')

# ============ GALLERY ============
GALLERY = [
 ('home.jpg','الشاشة الرئيسية'),
 ('sections.jpg','كل الأقسام في مكان واحد'),
 ('new-project.jpg','إنشاء مشروع جديد'),
 ('projects-list.jpg','قائمة المشاريع'),
 ('projects-table.jpg','جدول المشاريع'),
 ('project-tracking.jpg','متابعة المشروع والمقارنة بالتكاليف'),
 ('pricing.jpg','طريقة التسعير: هامش أو زيادة على التكلفة'),
 ('materials.jpg','مكتبة الخامات'),
 ('quote-view.jpg','عرض السعر داخل التطبيق'),
 ('quote-items.jpg','بنود عرض السعر'),
 ('pdf-quote.jpg','عرض السعر PDF النهائي'),
 ('calc.jpg','الأدوات الفنية لحسابات الكهرباء'),
 ('finance.jpg','المالية والمصروفات'),
 ('workers.jpg','إدارة العمالة'),
 ('suppliers.jpg','الموردون'),
 ('purchases.jpg','المشتريات'),
 ('work-orders.jpg','أوامر الشغل'),
 ('calendar.jpg','التقويم'),
 ('tasks.jpg','المهام والتذكيرات'),
 ('settings.jpg','الإعدادات'),
]
shots = ''.join(f'<figure class="shot">{phone_img(img, cap)}<figcaption>{cap}</figcaption></figure>' for img, cap in GALLERY)
gallery_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">واجهات حقيقية من الإصدار 1.0.2</span>
<h1>معرض التطبيق</h1>
<p class="lead">كل لقطة هنا من التطبيق الفعلي. ممنوع أي صورة توحي بواجهة أو وظيفة غير موجودة.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="shots">{shots}</div>
</div></section>
'''
page('gallery.html','معرض تطبيق WorkPilot | ورك بايلوت','لقطات شاشة حقيقية من واجهات تطبيق WorkPilot الإصدار الحالي.',gallery_body,'gallery.html')

# ============ ABOUT ============
about_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">قصتنا</span>
<h1>من نحن</h1>
<p class="lead">WorkPilot اتبنى من جوه الورشة، عشان الكهربائي والمقاول الصغير.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="legal"><h3>إحنا مين</h3><p>WorkPilot تطبيق أندرويد عربي بيطوّره كهربائي مصري يعرف المشكلة من جوه: التسعير بالتخمين، البنود اللي بتتنسى، وعروض الأسعار اللي بتطلع مش بالمستوى. التطبيق معمول عشان الكهربائيين والمقاولين الصغار والفنيين في مصر والخليج.</p></div>
<div class="legal"><h3>رسالتنا</h3><p>نخلي تسعير شغل الكهرباء حسابًا واضحًا مش تخمين: كل بند مسجل، التكلفة الحقيقية قدامك، وهامشك محسوب صح، وعرض سعرك يطلع منظم يعكس شغلك المحترف.</p></div>
<div class="legal"><h3>رؤيتنا</h3><p>نبقى الأداة الأساسية في جيب كل كهربائي ومقاول صغير في العالم العربي، ونوسع نفس الفكرة لباقي الصنايعية بعد ما نظبطها مع الكهربائية.</p></div>
<div class="legal"><h3>قواعدنا مع المستخدم</h3><ul>
<li>مفيش ميزة بنعلن عنها غير لما تكون موجودة ومتجربة فعلًا.</li>
<li>مفيش تقييمات وهمية ولا أرقام مستخدمين مفبركة.</li>
<li>التطبيق يشتغل أوفلاين بالكامل، والمزامنة اختيارك.</li>
<li>بياناتك ليك، وتقدر تحذف حسابك من التطبيق.</li>
</ul></div>
</div></section>
'''
page('about.html','من نحن | WorkPilot ورك بايلوت','تعرف على WorkPilot: تطبيق عربي لتسعير الأعمال الكهربائية، رسالته ورؤيته وقواعده مع المستخدم.',about_body,'about.html')

# ============ FAQ ============
faqs = [
 ('ما هو WorkPilot؟','تطبيق أندرويد عربي لتسعير الأعمال الكهربائية: يسجل بنود الشغلانة (خامات، مصنعية، مواصلات، هالك)، يحسب التكلفة الحقيقية والهامش، ويخرج عرض سعر PDF منظم.'),
 ('من يمكنه استخدامه؟','أي كهربائي أو مقاول صغير أو فني عايز يسعّر شغله صح وينظم مشاريعه. التطبيق عربي بالكامل وبسيط في الاستخدام.'),
 ('كيف يساعد الكهربائي؟','بيمنع نسيان البنود، بيحسب الهالك والمواصلات جوه التكلفة، وبيظبط الهامش، فالعرض اللي يقدمه للعميل مبني على حساب حقيقي مش تخمين.'),
 ('هل يناسب المقاولين؟','نعم. تقدر تنظم أكتر من مشروع، وتقارن التكلفة التقديرية بالفعلية، وتطلع تقارير PDF أو Excel لكل شغلانة.'),
 ('كيف يتم إعداد عرض السعر؟','بتنشئ مشروع، بتضيف البنود والنقاط، بتحدد هامشك (نسبة من سعر البيع أو إضافة على التكلفة)، وبعدين بضغطة يطلع عرض PDF مطابق لحساباتك على الشاشة.'),
 ('هل يمكن استخدامه دون إنترنت؟','نعم، التطبيق يعمل بالكامل بدون إنترنت. بياناتك بتتحفظ على جهازك، ولما النت يرجع تقدر تزامنها على حسابك.'),
 ('هل بيانات المستخدم محفوظة؟','بياناتك محفوظة على جهازك أولًا، ومتزامنة على حسابك لو فعلت المزامنة. وتقدر تحذف حسابك وبياناتك من التطبيق. التفاصيل في صفحة سياسة الخصوصية.'),
 ('هل التطبيق مجاني أم مدفوع؟','مجاني حاليًا في مرحلة الإطلاق. لو ده اتغير في المستقبل، هيتم الإعلان عنه بوضوح قبلها.'),
 ('كيف يمكن التواصل مع الدعم؟','من صفحة تواصل معنا على الموقع، أو على البريد abdoserag100@gmail.com، أو على حساباتنا في السوشيال ميديا.'),
]
faq_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">إجابات من النسخة الحالية</span>
<h1>الأسئلة الشائعة</h1>
<p class="lead">كل إجابة هنا متأكدة من إصدار 1.0.2 الفعلي، بدون تخمين في الخصوصية أو التسعير.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)}
</div></section>
'''
page('faq.html','الأسئلة الشائعة | WorkPilot ورك بايلوت','إجابات الأسئلة الشائعة عن تطبيق WorkPilot: الاستخدام بدون إنترنت، حفظ البيانات، الأسعار، وإعداد عروض الأسعار.',faq_body,'faq.html')

# ============ REVIEWS ============
reviews_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">تقييمات حقيقية فقط</span>
<h1>آراء وتجارب المستخدمين</h1>
<p class="lead">قاعدة ثابتة: مفيش تقييم بينشر هنا غير من مستخدم حقيقي، وبعد موافقة إدارة WorkPilot.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="empty"><b>لسه مفيش تقييمات منشورة</b>أول دفعة تجربة للتطبيق لسه بتجهز. لو جربت WorkPilot، شاركنا رأيك الحقيقي من النموذج تحت، وهنراجعه قبل النشر.</div>
<form class="review">
<h3 style="color:#fff;font-size:19px;font-weight:800">شارك تجربتك</h3>
<div class="grid g2">
<div><label>الاسم (اختياري)</label><input type="text" placeholder="اسمك أو كنيتك"></div>
<div><label>المهنة</label><select><option>كهربائي</option><option>مقاول</option><option>فني</option><option>أخرى</option></select></div>
</div>
<div><label>تقييمك</label><div class="stars">★ ★ ★ ★ ★</div></div>
<div><label>تجربتك مع التطبيق</label><textarea placeholder="احكيلنا إزاي WorkPilot ساعدك في شغلك..."></textarea></div>
<button class="btn" type="button">أرسل تجربتك</button>
<p class="fineprint">بإرسالك توافق على نشر تجربتك على الموقع بعد المراجعة. مفيش بيانات شخصية هتتنشر غير اللي تكتبه بنفسك. (النموذج تصميم، التفعيل في مرحلة التطوير)</p>
</form>
</div></section>
'''
page('reviews.html','آراء المستخدمين | WorkPilot ورك بايلوت','تقييمات وتجارب حقيقية من مستخدمي WorkPilot، مع إمكانية مشاركة تجربتك.',reviews_body,'reviews.html')

# ============ BLOG ============
posts = [
 ('تسعير','إزاي تسعّر النقطة في شغل الكهرباء؟','شرح عملي لوحدة النقطة (مفتاح أو بريزة) وإزاي بتتسعّر وتتكرر في البنود.'),
 ('حسابات','الفرق بين الهامش والإضافة على التكلفة','بمثال رقمي بسيط: نسبة من سعر البيع مقابل نسبة على التكلفة، وليه الخلط بينهم بيخسّر.'),
 ('نصايح','بنود بتتنسى في التسعير وتاكل ربحك','المواصلات والهالك والمصاريف الصغيرة، وإزاي تسجلها في كل شغلانة.'),
 ('عروض أسعار','3 أخطاء شائعة في عروض الأسعار','نسيان شروط الدفع، عدم تحديد المدة، وخلط الخامات بالمصنعية.'),
 ('إدارة مشاريع','إزاي تقارن التقديري بالفعلي بعد الشغلانة','ليه المقارنة دي أهم خطوة عشان تعرف ربحك الحقيقي.'),
 ('تقنية','ليه تطبيقك لازم يشتغل أوفلاين في الموقع؟','النت في مواقع الشغل مش مضمون، وإزاي WorkPilot بيحلها.'),
]
blog_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">من أرض الورشة</span>
<h1>المدونة</h1>
<p class="lead">مقالات متخصصة في الكهرباء والتسعير وإدارة تكاليف المشاريع. النشر يبدأ مع انطلاق الموقع.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="grid g3">
{''.join(f'<div class="card post"><div class="tagrow"><span>{t}</span><span class="soonpill">قريبًا</span></div><h3>{h}</h3><p>{p}</p></div>' for t,h,p in posts)}
</div>
</div></section>
'''
page('blog.html','المدونة | WorkPilot ورك بايلوت','مقالات متخصصة في تسعير الأعمال الكهربائية وإدارة تكاليف المشاريع ونصائح للفنيين والمقاولين.',blog_body,'blog.html')

# ============ CONTACT ============
contact_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">ردنا سريع</span>
<h1>تواصل معنا</h1>
<p class="lead">سؤال، اقتراح، أو شكوى؟ ابعتلنا وهنرد عليك.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="grid g2" style="align-items:start">
<form class="contact" style="margin-top:0" id="wp-contact">
<div><label>الاسم</label><input type="text" name="name" required placeholder="اسمك"></div>
<div><label>رقم التليفون أو الإيميل</label><input type="text" name="contact" required placeholder="عشان نقدر نرد عليك"></div>
<div><label>رسالتك</label><textarea name="message" required placeholder="اكتب سؤالك أو اقتراحك أو شكواك..."></textarea></div>
<div class="h-captcha" data-captcha="true"></div>
<button class="btn" type="submit" id="wp-contact-btn">أرسل الرسالة</button>
<p id="wp-contact-status" class="fineprint" role="status"></p>
<p class="fineprint">الرسائل بتوصل لإدارة WorkPilot مباشرة على البريد الرسمي. بياناتك بتُستخدم للرد عليك بس ومش بتتشارك مع أي حد.</p>
</form>
<script src="https://web3forms.com/client/script.js" async defer></script>
<script>
document.getElementById('wp-contact').addEventListener('submit', async function (e) {{
  e.preventDefault();
  var st = document.getElementById('wp-contact-status');
  var btn = document.getElementById('wp-contact-btn');
  btn.disabled = true; st.textContent = 'جاري الإرسال...';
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
      st.textContent = 'تمام، رسالتك وصلت. هنرد عليك في أقرب وقت.';
      this.reset();
    }} else {{
      st.textContent = 'حصلت مشكلة في الإرسال. جرب تاني أو ابعتلنا على البريد الرسمي.';
    }}
  }} catch (err) {{
    st.textContent = 'الإرسال محتاج إنترنت. جرب تاني أو ابعتلنا على البريد الرسمي.';
  }}
  btn.disabled = false;
}});
</script>
<div>
<div class="legal"><h3>البريد الرسمي</h3><p>abdoserag100@gmail.com</p></div>
<div class="legal"><h3>حساباتنا الرسمية</h3>
<p>تيك توك: tiktok.com/@work.pilot2<br>إنستجرام: instagram.com/workpilot.app<br>فيسبوك: صفحة WorkPilot ورك بايلوت<br>تليجرام: قناة ورك بايلوت (قريبًا)<br>يوتيوب: <a href="https://youtube.com/@pyramidthefourth5688" target="_blank" rel="noopener">قناة هرم الكهرباء</a> — محتوى تعليمي في المجال بهوية مستقلة عن التطبيق</p></div>
<div class="legal"><h3>اقتراح أو شكوى؟</h3><p>نفس النموذج بيستقبل الاقتراحات والشكاوى، وكل رسالة بتتراجع بنفسها.</p></div>
</div>
</div>
</div></section>
'''
page('contact.html','تواصل معنا | WorkPilot ورك بايلوت','تواصل مع فريق WorkPilot: نموذج رسائل، البريد الرسمي، وروابط الحسابات الرسمية.',contact_body,'contact.html')

# ============ PRIVACY ============
privacy_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">مسودة للمراجعة قبل النشر</span>
<h1>سياسة الخصوصية</h1>
<p class="lead">بلغة بسيطة وواضحة، من غير وعود قانونية غير متحققة.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="legal"><h3>البيانات اللي التطبيق بيخزنها</h3><p>بيانات مشاريعك وبنودك وحساباتك بتتحفظ على جهازك أولًا (قاعدة بيانات محلية). لو عملت حساب، بتتزامن نسخة على حسابك عشان ترجعها من أي جهاز.</p></div>
<div class="legal"><h3>بيانات الحساب</h3><p>عند إنشاء حساب بنطلب إيميل وكلمة سر. الإيميل بيتوثق وبيستخدم لاسترجاع الحساب. رقم التليفون اختياري وللتواصل بس.</p></div>
<div class="legal"><h3>مش بنبيع بياناتك</h3><p>مش بنبيع ولا بنشارك بياناتك الشخصية مع أي طرف ثالث لأغراض إعلانية.</p></div>
<div class="legal"><h3>حذف الحساب</h3><p>تقدر تحذف حسابك وبياناتك من داخل التطبيق في أي وقت.</p></div>
<div class="legal"><h3>بيانات الموقع</h3><p>الموقع مش بيجمع بيانات شخصية إلا اللي تبعته بنفسك في نموذج التواصل أو نموذج الآراء، وبيستخدم بس عشان نرد عليك أو ننشر رأيك بموافقتك. الرسائل بتوصل عن طريق Web3Forms وبتحتفظ بيها ٣٠ يوم وبعدين بتتمسح تلقائيًا.</p></div>
<div class="legal"><h3>التواصل</h3><p>أي طلب يخص بياناتك ابعته على abdoserag100@gmail.com.</p></div>
</div></section>
'''
page('privacy.html','سياسة الخصوصية | WorkPilot ورك بايلوت','سياسة خصوصية WorkPilot: ما البيانات المخزنة، وكيف تستخدم، وكيف تحذف حسابك.',privacy_body,'privacy.html')

# ============ TERMS ============
terms_body = f'''
<div class="phero"><div class="wrap">
<span class="badge">مسودة للمراجعة قبل النشر</span>
<h1>شروط الاستخدام</h1>
<p class="lead">قواعد بسيطة وعادلة لاستخدام التطبيق والموقع.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap">
<div class="legal"><h3>الغرض من التطبيق</h3><p>WorkPilot أداة مساعدة لتسعير الأعمال الكهربائية وإعداد عروض الأسعار وتنظيم المشاريع. الحسابات النهائية ومسؤولية العرض المقدم للعميل ترجع للمستخدم.</p></div>
<div class="legal"><h3>الاستخدام المقبول</h3><p>يُستخدم التطبيق والموقع للأغراض المشروعة فقط. يمنع محاولة العبث بالتطبيق أو انتحال صفة إدارة WorkPilot.</p></div>
<div class="legal"><h3>التوزيع الرسمي</h3><p>حمّل التطبيق من الروابط الرسمية على هذا الموقع أو حساباتنا الموثقة فقط. ممنوع إعادة توزيع التطبيق باسم مختلف.</p></div>
<div class="legal"><h3>المحتوى المنشور</h3><p>آراء المستخدمين بتتراجع قبل النشر، وبننشر بس الآراء الحقيقية بموافقة أصحابها.</p></div>
<div class="legal"><h3>التعديلات</h3><p>ممكن نحدث الشروط دي مع تطور التطبيق، وأي تغيير مهم هيتم الإعلان عنه على الموقع.</p></div>
</div></section>
'''
page('terms.html','شروط الاستخدام | WorkPilot ورك بايلوت','شروط استخدام تطبيق وموقع WorkPilot.',terms_body,'terms.html')

write_seo_files()
print('ALL PAGES BUILT')
