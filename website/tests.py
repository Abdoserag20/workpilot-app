#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
PAGES = ['index.html','features.html','how.html','gallery.html','about.html','faq.html','reviews.html','blog.html','contact.html','privacy.html','terms.html']
fail = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fail.append(msg)

def read(p):
    with open(os.path.join(D, p), encoding='utf-8') as f: return f.read()

# 1. every AR page has an EN pair and vice versa
for p in PAGES:
    check(os.path.exists(os.path.join(D,p)), 'AR page exists: '+p)
    check(os.path.exists(os.path.join(D,'en',p)), 'EN page exists: en/'+p)

# 2. per-page required tags
for base in ['', 'en/']:
    for p in PAGES:
        h = read(base+p)
        check('<title>' in h and len(re.search(r'<title>(.*?)</title>', h, re.S).group(1).strip())>5, base+p+': title')
        check(re.search(r'<meta name="description" content="[^"]{20,}"', h) is not None, base+p+': meta description')
        check('<h1>' in h or 'hero' in h, base+p+': h1')
        check(re.search(r'<html lang="%s"' % ('en' if base else 'ar'), h) is not None, base+p+': lang attr')
        for m in re.finditer(r'<img [^>]*>', h):
            check('alt=' in m.group(0), base+p+': img alt')
        check('<main id="main">' in h, base+p+': main landmark')
        check('class="skip"' in h, base+p+': skip link')
        check('hreflang' in h, base+p+': hreflang')

# 3. internal links resolve
for base in ['', 'en/']:
    for p in PAGES:
        h = read(base+p)
        for href in re.findall(r'href="([^"#:]+)(?:#[^"]*)?"', h):
            if href.startswith(('http','mailto:','sms:','tel:')) or href=='': continue
            target = os.path.normpath(os.path.join(D, base, href))
            check(os.path.exists(target), base+p+': link resolves -> '+href)

# 4. contact pages wired
for base in ['', 'en/']:
    h = read(base+'contact.html')
    check('5b66b977-0e0f-4ee6-9cd1-35c536ab756a' in h, base+'contact.html: access_key present')
    check('api.web3forms.com/submit' in h, base+'contact.html: submits to Web3Forms')
    check('h-captcha' in h, base+'contact.html: hCaptcha div')

# 5. no placeholder junk
for base in ['', 'en/']:
    for p in PAGES:
        h = read(base+p)
        for bad in ['href="#"', 'TODO', 'lorem', 'PLACEHOLDER']:
            check(bad not in h, base+p+': no '+bad)

# 6. download link + counter on both indexes
for base in ['', 'en/']:
    h = read(base+'index.html')
    check('releases/latest' in h, base+'index.html: download link')
    check('api.github.com/repos/' in h and "Abdoserag20/workpilot-app" in h, base+'index.html: live counter')

# 7. version claims consistent
for base in ['', 'en/']:
    for p in PAGES:
        h = read(base+p)
        check('1.0.1' not in h, base+p+': no stale 1.0.1')
        check('برقم التليفون' not in h and 'رقم تليفون وكلمة سر' not in h and 'phone number and password' not in h.lower(), base+p+': no stale phone-login claim')

# 8. seo files
check(os.path.exists(os.path.join(D,'sitemap.xml')), 'sitemap.xml exists')
check(os.path.exists(os.path.join(D,'robots.txt')), 'robots.txt exists')
sm = read('sitemap.xml')
check(sm.count('<url>') == 22, 'sitemap lists 22 urls (11 ar + 11 en)')

# 9. regression: blocks whose YAML has an empty `list: []` (Sveltia serializes these)
# must not emit empty list markup on the built pages
for base in ['', 'en/']:
    for p in PAGES:
        h = read(base+p)
        check(re.search(r'<ul>\s*</ul>', h) is None, base+p+': no empty <ul>')
        check(re.search(r'<ol>\s*</ol>', h) is None, base+p+': no empty <ol>')

print()
print('RESULT:', 'ALL PASS' if not fail else '%d FAILURES' % len(fail))
sys.exit(1 if fail else 0)
