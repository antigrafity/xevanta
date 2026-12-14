"""Generates the static pages and icon files for the Xevanta website.
Run: python3 build.py   (from the site/ folder)
"""
import os
import hashlib

OUT = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(OUT, "css", "style.css"), "rb") as stylesheet:
    CSS_VERSION = hashlib.sha256(stylesheet.read()).hexdigest()[:10]
ADDR = "Unit 06, 27th Floor, Kwong Fat Commercial Centre, 48 Kwong Wa Street, Mong Kok, Hong Kong"
MAPQ = ADDR.replace(" ", "+").replace(",", "%2C")

# ---------------------------------------------------------------- icons (24x24, stroke)
ICONS = {
 "radio": '<circle cx="12" cy="9" r="1.6"/><path d="M8.6 5.6a4.8 4.8 0 0 0 0 6.8M15.4 5.6a4.8 4.8 0 0 1 0 6.8M5.8 2.8a8.8 8.8 0 0 0 0 12.4M18.2 2.8a8.8 8.8 0 0 1 0 12.4M12 10.8 9 21.5M12 10.8l3 10.7M10 18h4"/>',
 "aperture": '<circle cx="12" cy="12" r="9.5"/><path d="M14.3 8l5.4 9.4M9.7 8h10.8M7.4 12l5.4-9.4M9.7 16 4.3 6.6M14.3 16H3.5M16.6 12l-5.4 9.4"/>',
 "camera": '<path d="M3 8.5A1.5 1.5 0 0 1 4.5 7h2.8l1.6-2.5h6.2L16.7 7h2.8A1.5 1.5 0 0 1 21 8.5v10a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5z"/><circle cx="12" cy="13.2" r="3.8"/><circle cx="12" cy="13.2" r="1.4"/><path d="M17.5 10h.01"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx=".8"/><path d="M9 2.5V6M15 2.5V6M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>',
 "sensor": '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><rect x="7.5" y="7.5" width="9" height="9" rx="1.5"/><path d="M7.5 12h9M12 7.5v9"/>',
 "module": '<path d="M12 3 3 7.8l9 4.8 9-4.8z"/><path d="m3 12.2 9 4.8 9-4.8"/><path d="m3 16.6 9 4.8 9-4.8"/>',
 "cable": '<path d="M7 21v-5a3 3 0 0 1 3-3h4a3 3 0 0 0 3-3V3"/><rect x="4.5" y="18" width="5" height="3.5" rx="1"/><rect x="14.5" y="2.5" width="5" height="3.5" rx="1"/><path d="M6 18v-1.5M8 18v-1.5M16 6v1.5M18 6v1.5"/>',
 "antenna": '<path d="M12 12v9.5M8 21.5h8M12 12l-6-9M12 12l6-9M7.4 5.1h9.2M9.2 7.8h5.6"/><circle cx="12" cy="12" r="1.3"/>',
 "power": '<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6z"/>',
 "lens": '<circle cx="12" cy="12" r="9.5"/><circle cx="12" cy="12" r="5.5"/><circle cx="12" cy="12" r="1.8"/><path d="M8.5 7.6A5.5 5.5 0 0 1 12 6.5"/>',
 "mount": '<path d="M12 3v7M9 3h6"/><rect x="6" y="10" width="12" height="4" rx="1"/><path d="M12 14v3M7 21l5-4 5 4"/>',
 "box": '<path d="M12 2.8 3.2 7.4v9.2L12 21.2l8.8-4.6V7.4z"/><path d="M3.2 7.4 12 12l8.8-4.6M12 12v9.2M7.6 5.1l8.8 4.6"/>',
 "factory": '<path d="M3 21V10l6 3.5V10l6 3.5V6l6-3v18z"/><path d="M7 17.5h2M11.5 17.5h2M16 17.5h2"/>',
 "server": '<rect x="3.5" y="3.5" width="17" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="17" height="7" rx="1.5"/><path d="M7 7h.01M7 17h.01M11 7h6M11 17h6"/>',
 "puzzle": '<path d="M9 3.5h3.2a1.8 1.8 0 1 1 3.6 0H19a1.5 1.5 0 0 1 1.5 1.5v3.2a1.8 1.8 0 1 0 0 3.6V19a1.5 1.5 0 0 1-1.5 1.5h-3.2a1.8 1.8 0 1 0-3.6 0H9A1.5 1.5 0 0 1 7.5 19v-3.2a1.8 1.8 0 1 1 0-3.6V5A1.5 1.5 0 0 1 9 3.5z"/>',
 "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m20.5 20.5-5.4-5.4M8 10.5h5M10.5 8v5"/>',
 "spec": '<path d="M6 2.5h8l4.5 4.5v14.5H6z"/><path d="M14 2.5V7h4.5M9 11.5h6M9 15h6M9 18.5h3.5"/>',
 "quote": '<rect x="4.5" y="3.5" width="15" height="18" rx="2"/><path d="M9 3.5V2.5h6v1M8.5 9.5h7M8.5 13h7M8.5 16.5h4"/>',
 "link": '<path d="M10 14a4.2 4.2 0 0 0 6 0l3-3a4.2 4.2 0 0 0-6-6l-1 1M14 10a4.2 4.2 0 0 0-6 0l-3 3a4.2 4.2 0 0 0 6 6l1-1"/>',
 "truck": '<path d="M2.5 6h11.5v10.5H2.5zM14 9.5h4l3.5 3.5v3.5H14"/><circle cx="6.5" cy="17.5" r="2"/><circle cx="17.5" cy="17.5" r="2"/>',
 "plane": '<path d="M21 15.6v-1.8l-7.6-4.6V4.4a1.6 1.6 0 0 0-3.2 0v4.8L2.6 13.8v1.8l7.6-2.3v4.9L8 19.8v1.7l3.8-1.1 3.8 1.1v-1.7l-2.2-1.6v-4.9z"/>',
 "ship": '<path d="M2.5 15.5 4.6 20h14.8l2.1-4.5z"/><path d="M5 15.5V10h14v5.5M8.5 10V6.5h7V10M12 3.5v3"/>',
 "globe": '<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M4 7h16M4 17h16"/>',
 "pin": '<path d="M12 21.5s-7-6.1-7-11.7a7 7 0 0 1 14 0c0 5.6-7 11.7-7 11.7z"/><circle cx="12" cy="9.8" r="2.6"/>',
 "shield": '<path d="M12 2.8 19.5 6v5.4c0 4.6-3.2 8.6-7.5 10-4.3-1.4-7.5-5.4-7.5-10V6z"/><path d="m8.8 12 2.2 2.2 4.3-4.4"/>',
 "chat": '<path d="M4 4.5h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H9.5L4.5 20.5V5.5a1 1 0 0 1 1-1"/><path d="M8 9h8M8 12.5h5"/>',
 "target": '<circle cx="12" cy="12" r="9.5"/><circle cx="12" cy="12" r="5.5"/><circle cx="12" cy="12" r="1.5"/>',
 "layers": '<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',
 "expand": '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5M9 9l-5-5M15 9l5-5M9 15l-5 5M15 15l5 5"/>',
 "sliders": '<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
 "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.2h5c0-.9.4-1.6 1.1-2.2A6 6 0 0 0 12 3z"/>',
 "handshake": '<path d="m11 17 2 2a1.4 1.4 0 0 0 2-2"/><path d="m14 14 2.5 2.5a1.4 1.4 0 0 0 2-2l-3.9-3.9a2 2 0 0 0-2.8 0l-.9.9a1.4 1.4 0 0 1-2-2l2.8-2.8a3.6 3.6 0 0 1 4.6-.4l.5.3a3 3 0 0 0 2.2.4L21 7"/><path d="m21 3 1 11h-2M3 3 2 14l6.5 6.5a1.4 1.4 0 0 0 2-2M3 4h8"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
 "send": '<path d="M21.5 2.5 10.8 13.2M21.5 2.5l-7 19-3.7-8.3-8.3-3.7z"/>',
 "upload": '<path d="M12 15.5V4M7 8.5l5-4.5 5 4.5M4 15v3.5A1.5 1.5 0 0 0 5.5 20h13a1.5 1.5 0 0 0 1.5-1.5V15"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "building": '<rect x="4.5" y="2.5" width="15" height="19" rx="1.5"/><path d="M9 6.5h1M14 6.5h1M9 10.5h1M14 10.5h1M9 14.5h1M14 14.5h1M10 21.5v-3h4v3"/>',
 "phone": '<path d="M21 16.4v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 1.1 3.7 2 2 0 0 1 3.1 1.5h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L7.1 9.4a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "tag": '<path d="M3 12.2V4.5A1.5 1.5 0 0 1 4.5 3h7.7l8.8 8.8a1.5 1.5 0 0 1 0 2.1l-7.1 7.1a1.5 1.5 0 0 1-2.1 0z"/><circle cx="8" cy="8" r="1.5"/>',
 "lock": '<rect x="4.5" y="10.5" width="15" height="11" rx="2"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 "info": '<circle cx="12" cy="12" r="9.5"/><path d="M12 11v5.5M12 7.5h.01"/>',
 "alert": '<path d="M10.3 3.9 2.4 18a2 2 0 0 0 1.7 3h15.8a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9.5v4M12 17h.01"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "direction": '<path d="M3 11 21 3l-8 18-2-8z"/>',
 "doc": '<path d="M6 2.5h8l4.5 4.5v14.5H6z"/><path d="M14 2.5V7h4.5"/>',
 "clock": '<circle cx="12" cy="12" r="9.5"/><path d="M12 6.5V12l3.5 2"/>',
}

IMG_DIR = os.path.join(OUT, "assets", "img")

def img(name):
    """Return the web path of a generated image if it exists (webp > jpg > png), else None."""
    for ext in ("webp", "jpg", "jpeg", "png"):
        if os.path.exists(os.path.join(IMG_DIR, f"{name}.{ext}")):
            return f"assets/img/{name}.{ext}"
    return None

def bg_style(name):
    src = img(name)
    # Custom-property URLs resolve relative to the stylesheet using them (css/).
    return f' style="--bg-img:url(\'../{src}\')"' if src else ""

def bg_cls(name):
    return " has-img" if img(name) else ""

def ico(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

def export_icons():
    d = os.path.join(OUT, "assets", "icons")
    os.makedirs(d, exist_ok=True)
    for k, v in ICONS.items():
        with open(os.path.join(d, f"{k}.svg"), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#1d6fe0" '
                    f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{v}</svg>\n')

# ---------------------------------------------------------------- layout
def head(title, desc, active):
    nav = [("index.html", "HOME", "home"), ("offerings.html", "OFFERINGS", "offerings"),
           ("about.html", "ABOUT", "about"), ("contact.html", "CONTACT", "contact")]
    act = ' class="active" aria-current="page"'
    links = "".join('<a href="%s"%s>%s</a>' % (h, act if k == active else "", t) for h, t, k in nav)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b1a4a">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/logo.png">
<link rel="icon" type="image/png" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@500;600;700;800&family=Source+Sans+3:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v={CSS_VERSION}">
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Xevanta Technologies Limited — home"><img src="assets/logo-header.png" alt="Xevanta Technologies Limited" width="320" height="77"></a>
  <nav class="nav" id="main-nav" aria-label="Main">{links}<a class="nav-cta" href="contact.html">SEND ENQUIRY</a></nav>
  <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="main-nav">{ico("menu")}</button>
  <div class="nav-backdrop" aria-hidden="true"></div>
</div></header>
<main id="main" tabindex="-1">
'''

FOOT = f'''</main>
<footer class="site-footer"><div class="wrap">
  <div class="foot-grid">
    <div class="foot-brand">
      <img src="assets/logo-white.png" alt="Xevanta Technologies Limited" width="320" height="77" loading="lazy">
      <p>Technology Equipment &amp; Components Supplier, with principal focus on radio communication and camera and optical imaging technology.</p>
    </div>
    <div><h2 class="foot-h">Company</h2><ul>
      <li><a href="index.html">Home</a></li><li><a href="offerings.html">Offerings</a></li>
      <li><a href="about.html">About</a></li><li><a href="contact.html">Contact</a></li>
      <li><a href="about.html#privacy">Privacy Policy</a></li></ul></div>
    <div><h2 class="foot-h">Offerings</h2><ul>
      <li><a href="offerings.html#radio">Radio Communication</a></li>
      <li><a href="offerings.html#imaging">Camera &amp; Optical Imaging</a></li>
      <li><a href="offerings.html#general">General Technology</a></li>
      <li><a href="offerings.html#sourcing">Sourcing Support</a></li></ul></div>
    <div><h2 class="foot-h">Office</h2>
      <div class="foot-addr">{ico("pin")}<span>Xevanta Technologies Ltd.<br>{ADDR}.</span></div>
      <p style="margin-top:18px"><a class="link-arrow" style="color:#5cc8ff" href="contact.html">Send an enquiry {ico("arrow")}</a></p>
    </div>
  </div>
  <div class="foot-bottom">
    <span>Copyright &copy; <span id="yr">2026</span> Xevanta Technologies Ltd. All rights reserved.</span>
    <span class="foot-tag">Connecting Technology. Delivering Solutions.</span>
  </div>
</div></footer>
<button class="to-top" aria-label="Back to top">{ico("arrow")}</button>
<script src="js/main.js"></script>
</body>
</html>
'''

def page_hero(crumb, title, text="", key=""):
    k = f"hero-{key}" if key else ""
    return f'''<section class="page-hero{bg_cls(k) if k else ''}"{bg_style(k) if k else ''}><div class="grid-bg"></div>
<div class="deco" aria-hidden="true"><span></span><span></span><span></span></div>
<div class="wrap">
  <div class="crumbs reveal"><a href="index.html">Home</a><span>/</span><span>{crumb}</span></div>
  <h1 class="reveal d1">{title}</h1>
  {f'<p class="reveal d2">{text}</p>' if text else ''}
</div></section>
'''

CTA = f'''<section class="cta-band"><div class="wrap">
<div class="cta-box reveal">
  <img class="mark" src="assets/mark.png" alt="" aria-hidden="true" width="300" height="233" loading="lazy">
  <div>
    <div class="eyebrow on-dark" style="color:#5cc8ff">Start an enquiry</div>
    <h2>Have a specific product or component requirement?</h2>
    <p>Share your specifications, part numbers, quantities, or reference information with us. Our team welcomes your enquiry.</p>
  </div>
  <div class="actions"><a class="btn btn-primary" href="contact.html">CONTACT US {ico("arrow")}</a></div>
</div></div></section>
'''

def media(name):
    src = img(name)
    return f'<div class="cat-media"><img src="{src}" alt="" loading="lazy" width="1200" height="750"></div>' if src else ""

def icon_box(key, icon, navy=""):
    src = img(f"icon-{key}")
    if src:
        return f'<div class="icon-img"><img src="{src}" alt="" width="128" height="128" loading="lazy"></div>'
    return f'<div class="icon-box{navy}">{ico(icon)}</div>'

def checks(items):
    return '<ul class="checks">' + "".join(
        f'<li><span class="tick">{ico("check")}</span>{t}</li>' for t in items) + '</ul>'

# ---------------------------------------------------------------- HOME
GLOBE = '''<svg viewBox="0 0 400 400" aria-hidden="true">
<defs>
 <radialGradient id="gg" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#1d4fb0"/><stop offset="1" stop-color="#071238"/></radialGradient>
 <linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#5cc8ff"/><stop offset="1" stop-color="#2f86ff"/></linearGradient>
</defs>
<circle cx="200" cy="200" r="196" fill="none" stroke="rgba(140,180,255,.15)"/>
<circle cx="200" cy="200" r="150" fill="url(#gg)"/>
<g fill="none" stroke="rgba(160,200,255,.28)" stroke-width="1">
 <ellipse cx="200" cy="200" rx="150" ry="52"/><ellipse cx="200" cy="200" rx="150" ry="104"/>
 <line x1="50" y1="200" x2="350" y2="200"/>
 <g class="globe-spin"><ellipse cx="200" cy="200" rx="52" ry="150"/><ellipse cx="200" cy="200" rx="104" ry="150"/><line x1="200" y1="50" x2="200" y2="350"/></g>
</g>
<g fill="none" stroke="url(#gl)" stroke-width="1.6" stroke-dasharray="4 6">
 <path d="M262 182 Q215 110 160 132"/><path d="M262 182 Q240 150 212 166"/><path d="M262 182 Q300 230 286 248"/><path d="M262 182 Q170 210 96 168"/>
</g>
<g fill="#5cc8ff">
 <circle cx="160" cy="132" r="5"/><circle cx="212" cy="166" r="5"/><circle cx="286" cy="248" r="5"/><circle cx="96" cy="168" r="5"/><circle cx="240" cy="200" r="4"/>
</g>
<circle cx="262" cy="182" r="9" fill="#fff"/><circle cx="262" cy="182" r="18" fill="none" stroke="#fff" stroke-opacity=".5"><animate attributeName="r" values="9;26;9" dur="3s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".7;0;.7" dur="3s" repeatCount="indefinite"/></circle>
<text x="276" y="172" fill="#fff" font-family="Lexend,sans-serif" font-size="13" font-weight="700">Hong Kong</text>
</svg>'''

home = head("Xevanta Technologies Ltd. | Technology Equipment & Components Supplier",
            "Hong Kong-based supplier of technology equipment and components, focused on radio communication and camera and optical imaging technology.",
            "home") + f'''
<section class="hero{bg_cls("hero-home")}"{bg_style("hero-home")}><div class="grid-bg"></div>
<div class="wrap hero-grid">
  <div>
    <div class="pill reveal"><b>HK</b> Technology Equipment &amp; Components Supplier</div>
    <h1 class="reveal d1">Connecting Technology.<br><span class="grad-text">Delivering Solutions.</span></h1>
    <p class="lead reveal d2">Xevanta Technologies Ltd. supports business and industrial procurement requirements through the supply of technology equipment and electronic components, with principal focus on radio communication technology and camera and optical imaging technology.</p>
    <div class="actions reveal d3">
      <a class="btn btn-primary" href="offerings.html">EXPLORE OFFERINGS {ico("arrow")}</a>
      <a class="btn btn-glass" href="contact.html">CONTACT US</a>
    </div>
  </div>
  <div class="orbit reveal d2" aria-hidden="true">
    <div class="ring r1"></div><div class="ring r2"></div><div class="ring r3"></div>
    <div class="core"><img src="assets/mark.png" alt="" width="300" height="233"></div>
    <div class="chip c1"><span class="ci">{ico("radio")}</span><div>Radio Communication<small>Equipment &amp; components</small></div></div>
    <div class="chip c2"><span class="ci">{ico("aperture")}</span><div>Optical Imaging<small>Cameras, lenses, modules</small></div></div>
    <div class="chip c3"><span class="ci">{ico("chip")}</span><div>Electronic Components<small>Parts &amp; assemblies</small></div></div>
    <div class="chip c4"><span class="ci">{ico("globe")}</span><div>International Enquiries<small>Air &amp; sea freight</small></div></div>
  </div>
</div>
<div class="cap-strip"><div class="wrap">
  <div class="cap">{ico("box")}<div><strong>Complete Equipment</strong><span>Full devices and systems</span></div></div>
  <div class="cap">{ico("chip")}<div><strong>Individual Components</strong><span>Parts, modules, accessories</span></div></div>
  <div class="cap">{ico("search")}<div><strong>Sourcing Coordination</strong><span>Requirement-led review</span></div></div>
  <div class="cap">{ico("ship")}<div><strong>Air &amp; Sea Freight</strong><span>Coordinated per order</span></div></div>
</div></div>
</section>

<section><div class="wrap split">
  <div class="reveal brief-col" style="position:relative;max-width:500px">
    <div class="brief" aria-hidden="true">
      <div class="brief-top"><div><p class="brief-title">Enquiry Brief</p><small>Requirement review</small></div><span class="status">In review</span></div>
      <div class="brief-row"><span class="bi">{ico("tag")}</span><div><label>Product description</label><div class="bar" style="width:86%"></div></div></div>
      <div class="brief-row"><span class="bi">{ico("spec")}</span><div><label>Part number / specification</label><div class="bar" style="width:62%"></div></div></div>
      <div class="brief-row"><span class="bi">{ico("layers")}</span><div><label>Quantity</label><div class="bar" style="width:34%"></div></div></div>
      <div class="brief-row"><span class="bi">{ico("pin")}</span><div><label>Delivery destination</label><div class="bar" style="width:54%"></div></div></div>
      <div class="brief-steps"><span class="on"></span><span class="on"></span><span></span><span></span></div>
    </div>
    <div class="float-badge fb1" aria-hidden="true">{ico("link")}<div>Sourcing options<small>Coordinated for review</small></div></div>
    <div class="float-badge fb2" aria-hidden="true">{ico("quote")}<div>Quotation<small>Supply details agreed</small></div></div>
  </div>
  <div class="reveal d1">
    <div class="eyebrow">Who we are</div>
    <h2>Finding the right equipment and components, made straightforward.</h2>
    <p class="lead-lg">Finding the right equipment and components is an important part of maintaining reliable operations. Xevanta Technologies works with customer requirements to identify relevant products and coordinate sourcing and supply options.</p>
    {checks(["From complete equipment to individual parts", "Careful review of every requirement", "Clear communication and practical supply coordination"])}
    <a class="btn btn-dark" href="about.html">ABOUT XEVANTA {ico("arrow")}</a>
  </div>
</div></section>

<section class="soft"><div class="wrap">
  <div class="sec-head center reveal">
    <div class="eyebrow">Featured supply categories</div>
    <h2>Technology we supply</h2>
    <p>Complete equipment and individual parts across our principal technology categories.</p>
  </div>
  <div class="cards c3">
    <article class="cat reveal{" has-media" if img("product-radio") else ""}">{media("product-radio")}<span class="num">01</span>{icon_box("radio","radio","")}
      <h3>Radio Communication Equipment &amp; Components</h3>
      <p>Radio communication devices, transceivers, modules, radio frequency components, accessories, and supporting hardware.</p>
      <a class="link-arrow" href="offerings.html#radio">Explore category {ico("arrow")}</a></article>
    <article class="cat reveal d1{" has-media" if img("product-imaging") else ""}">{media("product-imaging")}<span class="num">02</span>{icon_box("imaging","aperture","")}
      <h3>Camera &amp; Optical Imaging Equipment and Components</h3>
      <p>Camera equipment, optical lenses, camera modules, imaging components, and related hardware.</p>
      <a class="link-arrow" href="offerings.html#imaging">Explore category {ico("arrow")}</a></article>
    <article class="cat reveal d2{" has-media" if img("product-general") else ""}">{media("product-general")}<span class="num">03</span>{icon_box("general","chip"," navy")}
      <h3>General Technology Supplies</h3>
      <p>Selected electronic components, industrial technology equipment, technical hardware, and other specialized supply items.</p>
      <a class="link-arrow" href="offerings.html#general">Explore category {ico("arrow")}</a></article>
  </div>
</div></section>

<section class="dark on-dark"><div class="grid-bg"></div><div class="wrap">
  <div class="sec-head center reveal">
    <div class="eyebrow">How we work</div>
    <h2>From requirement to supply</h2>
    <p>Our supply support begins with understanding the requested product, its technical requirements, quantity, and delivery expectations.</p>
  </div>
  <div class="process">
    <div class="step reveal"><div class="sn">{ico("chat")}</div><h3>Share Your Requirement</h3><p>Send product descriptions, part numbers, specifications, and quantities.</p></div>
    <div class="step reveal d1"><div class="sn">{ico("search")}</div><h3>Requirement Review</h3><p>We review technical details and delivery expectations.</p></div>
    <div class="step reveal d2"><div class="sn">{ico("quote")}</div><h3>Sourcing &amp; Quotation</h3><p>We review sourcing options and coordinate quotation details.</p></div>
    <div class="step reveal d3"><div class="sn">{ico("truck")}</div><h3>Order &amp; Delivery</h3><p>Order and delivery coordination, as agreed for each transaction.</p></div>
  </div>
</div></section>

<section><div class="wrap split">
  <div class="reveal">
    <div class="eyebrow">International enquiries</div>
    <h2>Based in Hong Kong. Welcoming enquiries across international markets.</h2>
    <p class="lead-lg">Enquiries from other regions may also be considered, subject to product availability, shipping feasibility, and applicable requirements.</p>
    <div class="mtags">
      <span>{ico("globe")}Europe</span><span>{ico("globe")}Middle East &amp; UAE</span><span>{ico("globe")}Asia</span>
      <span>{ico("globe")}ASEAN</span><span>{ico("globe")}North America &amp; US</span>
    </div>
    <p style="margin-top:30px"><a class="link-arrow" href="about.html#markets">Markets &amp; shipping {ico("arrow")}</a></p>
  </div>
  <div class="globe-wrap reveal d1">{GLOBE}</div>
</div></section>
{CTA}''' + FOOT

# ---------------------------------------------------------------- OFFERINGS
def offer_visual(key, icon, tg):
    main = img(f"product-{key}") if key else None
    if not main:
        return f'<div class="offer-visual reveal"><div class="grid-bg"></div><div class="big">{ico(icon)}</div>{tg}</div>'
    thumbs = [t for t in (img(f"product-{key}-detail-1"), img(f"product-{key}-detail-2")) if t]
    th = "".join(f'<div class="ot"><img src="{t}" alt="" loading="lazy" width="800" height="500"></div>' for t in thumbs)
    return (f'<div class="offer-media reveal"><div class="offer-visual has-img"><img class="ov-img" src="{main}" alt="" loading="lazy" width="1500" height="1200">{tg}</div>'
            + (f'<div class="offer-thumbs">{th}</div>' if th else "") + '</div>')

def offer(id_, rev, icon, eyebrow, title, text, items, tags, num, key=None):
    lis = "".join(f'<li>{ico(i)}<span>{t}</span></li>' for i, t in items)
    tg = "".join(f'<span class="tag t{n+1}">{t}</span>' for n, t in enumerate(tags))
    return f'''<div id="{id_}" class="offer anchor{' rev' if rev else ''}">
  {offer_visual(key, icon, tg)}
  <div class="reveal d1">
    <div class="eyebrow">{num} — {eyebrow}</div>
    <h2>{title}</h2>
    <p class="lead-lg">{text}</p>
    <ul class="feat-list">{lis}</ul>
  </div>
</div>'''

offerings = head("Offerings | Xevanta Technologies Ltd.",
                 "Radio communication, camera and optical imaging, and general technology equipment and components.",
                 "offerings") + page_hero("Offerings", "Products &amp; Components", key="offerings", text=
                 "Xevanta supplies both complete equipment and individual parts and components. Product availability, specifications, and sourcing arrangements are reviewed according to each enquiry.") + f'''
<section style="padding-top:20px;padding-bottom:20px"><div class="wrap">
{offer("radio", False, "radio", "Principal focus", "Radio Communication Equipment &amp; Components",
  "We support procurement requirements for radio communication equipment and related components. Depending on the requirement, supply enquiries may cover complete devices as well as the parts and accessories used with communication equipment.",
  [("radio","Radio communication equipment and transceivers"),("module","Radio modules and electronic assemblies"),
   ("chip","Radio frequency components and related parts"),("antenna","Antennas, connectors, cables, and accessories"),
   ("power","Power, interface, and supporting electronic components")],
  ["Transceivers","RF Components","Antennas","Connectors &amp; Cables"], "01", "radio")}
{offer("imaging", True, "aperture", "Principal focus", "Camera &amp; Optical Imaging Equipment and Components",
  "We support enquiries for camera equipment and related optical and electronic components, including complete equipment and selected replacement or integration parts.",
  [("camera","Camera equipment and related components"),("lens","Optical lenses and lens assemblies"),
   ("sensor","Camera modules and imaging sensors"),("chip","Imaging-related electronic components"),
   ("mount","Mounting accessories and supporting hardware")],
  ["Optical Lenses","Camera Modules","Imaging Sensors","Mounting Hardware"], "02", "imaging")}
{offer("general", False, "chip", "Broader scope", "General Technology Supplies",
  "In addition to our principal focus areas, Xevanta can review enquiries for a broader range of technology and industrial supply items, subject to product scope and sourcing feasibility.",
  [("chip","Electronic components and accessories"),("factory","Industrial technology equipment"),
   ("server","Technical and system hardware"),("puzzle","Specialized equipment and related parts"),
   ("search","General procurement and sourcing requirements")],
  ["Electronic Parts","Industrial Equipment","System Hardware","Specialized Items"], "03", "general")}
</div></section>

<section id="sourcing" class="soft anchor"><div class="wrap">
  <div class="sec-head center reveal">
    <div class="eyebrow">Supply &amp; sourcing support</div>
    <h2>Services that support your procurement</h2>
    <p>Beyond supplying equipment and components, we help customers move from an initial requirement to a suitable product and supply arrangement.</p>
  </div>
  <div class="cards c2">
    <div class="svc reveal"><div class="icon-box">{ico("box")}</div><div><h3>Equipment &amp; Component Supply</h3><p>Supply of complete equipment and individual parts and components across our principal technology categories and selected general technology supply requirements.</p></div></div>
    <div class="svc reveal d1"><div class="icon-box">{ico("link")}</div><div><h3>Procurement &amp; Sourcing Solutions</h3><p>Reviewing part numbers and specifications, identifying potential supply options, coordinating supplier and product information, and supporting quotation and order arrangements.</p></div></div>
    <div class="svc reveal"><div class="icon-box navy">{ico("bulb")}</div><div><h3>Product &amp; Technical Advisory</h3><p>Product selection guidance, review of customer-provided specifications, component compatibility considerations, configuration options, and alternative product recommendations.</p></div></div>
    <div class="svc reveal d1"><div class="icon-box navy">{ico("sliders")}</div><div><h3>Customization &amp; Configuration Coordination</h3><p>Where appropriate, we coordinate configuration changes or product adaptations with relevant manufacturers or qualified technical partners, such as component selection, connector and cable configuration, mounting arrangements, and housing requirements. Feasibility and responsibility are assessed and agreed individually.</p></div></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="sec-head center reveal">
    <div class="eyebrow">Our process</div>
    <h2>How an enquiry moves forward</h2>
  </div>
  <div class="process light">
    <div class="step reveal"><div class="sn">{ico("spec")}</div><h3>Specification Review</h3><p>Review of product descriptions, part numbers, and technical specifications.</p></div>
    <div class="step reveal d1"><div class="sn">{ico("search")}</div><h3>Sourcing Enquiries</h3><p>Sourcing enquiries for equipment and components, with product and supplier information coordinated.</p></div>
    <div class="step reveal d2"><div class="sn">{ico("quote")}</div><h3>Quotation</h3><p>Quotation and supply-detail coordination.</p></div>
    <div class="step reveal d3"><div class="sn">{ico("truck")}</div><h3>Order &amp; Delivery</h3><p>Order and delivery coordination, as agreed for each transaction.</p></div>
  </div>
</div></section>
{CTA}''' + FOOT

# ---------------------------------------------------------------- ABOUT
about = head("About | Xevanta Technologies Ltd.",
             "About Xevanta Technologies Ltd.: company introduction, markets, warranty policy, why us, and privacy policy.",
             "about") + page_hero("About", "About Xevanta", key="about", text=
             "A Hong Kong-based general supplier of technology equipment and electronic components.") + f'''
<nav class="subnav" aria-label="About sections"><div class="wrap">
  <a href="#company">Company Introduction</a><a href="#markets">Our Markets</a><a href="#warranty">Warranty Policy</a><a href="#why">Why Us?</a><a href="#privacy">Privacy Policy</a>
</div></nav>

<section id="company" class="anchor"><div class="wrap split" style="align-items:start">
  <div class="reveal">
    <div class="eyebrow">Company introduction</div>
    <h2>Supporting procurement across selected technology categories.</h2>
  </div>
  <div class="reveal d1">
    <p class="lead-lg">Xevanta Technologies Ltd. is a Hong Kong-based general supplier of technology equipment and electronic components. The company supports procurement requirements across selected technology and industrial categories, with particular focus on radio communication technology and camera and optical imaging technology.</p>
    <p class="muted">Our supply scope includes complete equipment as well as individual parts and components. By reviewing customer requirements and coordinating sourcing options, we aim to help customers identify suitable products for their business, technical, and operational needs.</p>
    <p class="muted">Every enquiry is considered with attention to the product details and requirements provided.</p>
  </div>
</div>
<div class="wrap"><div class="values">
  <div class="value reveal">{ico("chat")}<strong>Professional Communication</strong><span>Clear, consistent discussions throughout every enquiry.</span></div>
  <div class="value reveal d1">{ico("shield")}<strong>Responsible Business Practices</strong><span>Accurate, transparent handling of supply details.</span></div>
  <div class="value reveal d2">{ico("target")}<strong>Practical Approach to Supply</strong><span>Focused on what each requirement actually needs.</span></div>
</div></div></section>

<section id="markets" class="soft anchor"><div class="wrap split" style="align-items:start">
  <div class="reveal">
    <div class="eyebrow">Our markets</div>
    <h2>Commercial and industrial applications</h2>
    <p class="lead-lg">Xevanta welcomes enquiries from businesses and organizations with equipment and component requirements across relevant commercial and industrial applications.</p>
  </div>
  <div class="reveal d1"><div class="mtags" style="margin-top:0">
    <span>{ico("factory")}Industrial and commercial operations</span>
    <span>{ico("radio")}Radio communication and connectivity applications</span>
    <span>{ico("aperture")}Imaging and optical equipment applications</span>
    <span>{ico("layers")}Technology procurement and distribution</span>
    <span>{ico("search")}Specialized equipment sourcing</span>
  </div></div>
</div></section>

<section class="dark on-dark"><div class="grid-bg"></div><div class="wrap">
  <div class="split" style="align-items:start">
    <div class="reveal">
      <div class="eyebrow">International market reach</div>
      <h2>Enquiries welcome from international markets</h2>
      <p>Enquiries from other regions may also be considered, subject to product availability, shipping feasibility, and applicable requirements.</p>
    </div>
    <div class="regions reveal d1" style="margin-top:0">
      <div class="region">{ico("globe")}<div><strong>Europe</strong></div></div>
      <div class="region">{ico("globe")}<div><strong>Middle East</strong><small>Including the UAE</small></div></div>
      <div class="region">{ico("globe")}<div><strong>Asia</strong></div></div>
      <div class="region">{ico("globe")}<div><strong>ASEAN</strong></div></div>
      <div class="region wide">{ico("globe")}<div><strong>North America</strong><small>Including the United States</small></div></div>
    </div>
  </div>
  <div class="sec-head reveal" style="margin:90px 0 34px">
    <div class="eyebrow">International shipping &amp; logistics</div>
    <h2>Air freight or sea freight</h2>
    <p>Xevanta can coordinate international shipping arrangements, subject to the nature of the goods, shipment size and weight, destination, delivery schedule, carrier availability, and applicable import, export, and transit requirements.</p>
  </div>
  <div class="cards c2">
    <div class="ship reveal{bg_cls("ship-air")}"{bg_style("ship-air")}>{ico("plane","ico bigico")}<div class="icon-box">{ico("plane")}</div><h3>Air Freight</h3><p>May be considered for time-sensitive shipments, smaller consignments, and selected equipment or components where air transport is suitable.</p></div>
    <div class="ship reveal d1{bg_cls("ship-sea")}"{bg_style("ship-sea")}>{ico("ship","ico bigico")}<div class="icon-box">{ico("ship")}</div><h3>Sea Freight</h3><p>May be considered for larger consignments, consolidated cargo, and shipments where ocean transport is an appropriate option.</p></div>
  </div>
  <div class="terms reveal">{ico("doc")}<div><strong>Shipping Terms</strong><p>Shipping arrangements, freight charges, insurance responsibilities, customs formalities, and delivery terms are agreed for each order. Where applicable, the relevant Incoterms&reg; rule and named place will be stated in the quotation or sales contract.</p></div></div>
</div></section>

<section id="warranty" class="anchor"><div class="wrap">
  <div class="panel tinted reveal"><span class="corner"></span>
    <div class="panel-grid">
      <div class="icon-box">{ico("shield")}</div>
      <div>
        <div class="eyebrow">Warranty policy</div>
        <h2>Warranty</h2>
        <p class="lead-lg">Warranty coverage, where applicable, is subject to the product, manufacturer terms, supplier conditions, and the agreed terms of each transaction. Customers should review the warranty information provided with the quotation or order confirmation.</p>
        <p class="muted">For warranty-related questions, contact Xevanta through the website enquiry form and include the product description, order reference (if available), and a summary of the issue.</p>
        <a class="btn btn-dark" href="contact.html">WARRANTY ENQUIRY {ico("arrow")}</a>
      </div>
    </div>
  </div>
</div></section>

<section id="why" class="soft anchor"><div class="wrap">
  <div class="sec-head center reveal">
    <div class="eyebrow">Why us?</div>
    <h2>Why work with Xevanta</h2>
  </div>
  <div class="why">
    <div class="w reveal"><div class="n">01</div>{ico("box")}<h3>Equipment and Component Supply</h3><p>We consider requirements for both complete equipment and individual parts and components.</p></div>
    <div class="w reveal d1"><div class="n">02</div>{ico("target")}<h3>Focused Technology Categories</h3><p>Our principal areas of focus are radio communication and camera and optical imaging technologies.</p></div>
    <div class="w reveal d2"><div class="n">03</div>{ico("expand")}<h3>Broader Sourcing Scope</h3><p>Our general supply approach allows us to review additional technology and industrial procurement enquiries.</p></div>
    <div class="w reveal"><div class="n">04</div>{ico("spec")}<h3>Requirement-Led Approach</h3><p>We pay attention to product descriptions, specifications, quantities, and delivery requirements.</p></div>
    <div class="w reveal d1"><div class="n">05</div>{ico("chat")}<h3>Clear Business Communication</h3><p>We aim to keep sourcing discussions and supply details clear throughout the enquiry process.</p></div>
  </div>
</div></section>

<section id="privacy" class="anchor"><div class="wrap" style="max-width:900px">
  <div class="panel reveal"><span class="corner"></span>
    <div class="panel-grid">
      <div class="icon-box navy">{ico("lock")}</div>
      <div>
        <div class="eyebrow">Privacy policy</div>
        <h2>Privacy Policy</h2>
        <p class="muted">Information submitted through the website contact form is used to help Xevanta Technologies Ltd. review and respond to enquiries. The form collects only information reasonably necessary to handle the enquiry, such as your name, company (if applicable), email address, contact number, subject, message, and optional supporting attachments.</p>
        <div class="policy">
          <div><h3>How we use your information</h3><p>We use the information you submit to review your enquiry, prepare a response or quotation, and communicate with you about your requirement.</p></div>
          <div><h3>Who may access it</h3><p>Your information is accessed only by Xevanta staff who handle enquiries and, where needed to answer your enquiry, by relevant suppliers or service providers. We do not sell your personal information.</p></div>
          <div><h3>How long we keep it</h3><p>We keep enquiry information only for as long as it is needed for the purposes above or as required by law.</p></div>
          <div><h3>Your requests</h3><p>You may ask to access or correct your personal information, or ask a question about this policy, by contacting us through the <a href="contact.html">enquiry form</a>.</p></div>
        </div>
      </div>
    </div>
  </div>
</div></section>
{CTA}''' + FOOT

# ---------------------------------------------------------------- CONTACT
def field(name, label, icon, kind="input", required=False, extra="", full=False):
    req = '<span class="req" aria-hidden="true">*</span>' if required else '<span class="opt">(optional)</span>'
    r = " required" if required else ""
    if kind == "textarea":
        ctl = f'<textarea id="{name}" name="{name}"{r} aria-describedby="{name}-err" {extra}></textarea>'
    elif kind == "select":
        ctl = f'<select id="{name}" name="{name}"{r} aria-describedby="{name}-err">{extra}</select>'
    else:
        ctl = f'<input id="{name}" name="{name}"{r} aria-describedby="{name}-err" {extra}>'
    cls = "input ta" if kind == "textarea" else "input"
    return f'''<div class="field"><label for="{name}">{label} {req}</label><div class="{cls}">{ico(icon)}{ctl}</div><div class="err" id="{name}-err" data-err="{name}"></div></div>'''

OPTS = "".join(f"<option>{o}</option>" for o in [
    "Radio communication equipment / components", "Camera &amp; optical imaging equipment / components",
    "General technology supplies", "Quotation request", "Warranty question", "Other"])

contact = head("Contact | Xevanta Technologies Ltd.",
               "Send a product enquiry or sourcing request to Xevanta Technologies Ltd., Mong Kok, Hong Kong.",
               "contact") + page_hero("Contact", "Let’s talk about your requirement", key="contact", text=
               "For product enquiries, component requirements, or sourcing requests, send us a message using the online enquiry form. Include as much relevant product information as possible.") + f'''
<section style="padding-top:0"><div class="wrap contact-wrap">
  <div class="form-card reveal">
    <div class="eyebrow">Online enquiry</div>
    <h2>Send us your enquiry</h2>
    <p class="muted" style="margin-bottom:30px">Fields marked <span style="color:#c3332a" aria-hidden="true">*</span> are required.</p>
    <form id="enquiry-form" novalidate>
      <div class="alert ok" role="status" tabindex="-1">{ico("check")}<span>Thank you for contacting Xevanta Technologies Ltd. Your enquiry has been submitted successfully. Our team will review your message.</span></div>
      <div class="err-summary" tabindex="-1" role="alert" aria-labelledby="err-title"><h3 id="err-title">{ico("alert")}Please check the following</h3><ul></ul></div>
      <div class="alert bad" role="alert" tabindex="-1">{ico("alert")}<span>Sorry, your enquiry could not be sent. Your details are still in the form, so you can try again in a moment.</span></div>
      <div class="form-row">
        {field("name","Name","user",required=True,extra='autocomplete="name" placeholder="Your full name"')}
        {field("company","Company","building",extra='autocomplete="organization" placeholder="Company name"')}
      </div>
      <div class="form-row">
        {field("email","Email Address","mail",required=True,extra='type="email" autocomplete="email" placeholder="name@company.com"')}
        {field("phone","Contact Number","phone",extra='type="tel" autocomplete="tel" placeholder="+852 ..."')}
      </div>
      {field("subject","Subject / Enquiry Type","tag","select",required=True,extra='<option value="">Select an enquiry type</option>'+OPTS)}
      {field("message","Message","chat","textarea",required=True,extra='placeholder="Product description, part numbers, specifications, quantities, delivery destination..."')}
      <div class="field"><label>Product Pictures / Technical Documents <span class="opt">(optional)</span></label>
        <label class="drop" for="attachment">
          <span class="di">{ico("upload")}</span>
          <div><strong class="fname">Click to upload or drag a file here</strong><span id="attachment-help">PDF, images, Office documents, TXT or ZIP. Max 10 MB.</span></div>
          <input id="attachment" name="attachment" type="file" aria-describedby="attachment-help attachment-err" accept=".pdf,.png,.jpg,.jpeg,.doc,.docx,.xls,.xlsx,.txt,.zip">
        </label>
        <div class="err" id="attachment-err" data-err="attachment"></div>
      </div>
      <div class="hp" aria-hidden="true"><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></div>
      <div class="form-foot">
        <p class="form-note">{ico("lock")}<span>Please provide accurate contact details and relevant product information. Do not submit passwords, payment card details, or other sensitive personal information. See our <a href="about.html#privacy">Privacy Policy</a>.</span></p>
        <button class="btn btn-primary" type="submit">SEND ENQUIRY {ico("send")}</button>
      </div>
    </form>
  </div>

  <aside class="side">
    <div class="info reveal d1">
      <h3>{ico("building")}Company Address</h3>
      <address><strong>Xevanta Technologies Ltd.</strong><br>Unit 06, 27th Floor,<br>Kwong Fat Commercial Centre,<br>48 Kwong Wa Street, Mong Kok,<br>Hong Kong</address>
    </div>
    <div class="info dark-card reveal d2">
      <h3>{ico("spec")}Helpful details to include</h3>
      <ul>
        <li>{ico("check")}Product description or reference</li>
        <li>{ico("check")}Part numbers and technical specifications</li>
        <li>{ico("check")}Required quantities</li>
        <li>{ico("check")}Delivery destination and expectations</li>
        <li>{ico("check")}Product pictures or technical documents</li>
      </ul>
    </div>
    <div class="map-card reveal d3">
      <iframe title="Map showing Xevanta Technologies Ltd., Kwong Fat Commercial Centre, Mong Kok" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={MAPQ}&amp;output=embed"></iframe>
      <div class="mc-foot"><span>Mong Kok, Kowloon, Hong Kong</span><a class="link-arrow" href="https://www.google.com/maps/dir/?api=1&amp;destination={MAPQ}" target="_blank" rel="noopener">Directions {ico("direction")}</a></div>
    </div>
  </aside>
</div></section>
''' + FOOT

import re as _re
_COMPOUND = _re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)+")

def nobreak_compounds(html):
    """Wrap hyphenated words in visible text so a line never ends with '-'."""
    parts = _re.split(r"(<script.*?</script>|<style.*?</style>|<[^>]+>)", html, flags=_re.S)
    return "".join(p if p.startswith("<") else _COMPOUND.sub(lambda w: f'<span class="nw">{w.group(0)}</span>', p) for p in parts)

# Title Case for headings: capitalise every word except short connecting words
# (articles, conjunctions, prepositions). First/last word and words after . : ? ! stay capitalised.
SMALL_WORDS = {"a", "an", "the", "and", "but", "or", "nor", "for", "so", "yet", "as", "at", "by", "in", "of",
               "on", "to", "up", "via", "per", "from", "with", "into", "onto", "over", "across", "than"}
_WORD = _re.compile(r"&[#\w]+;|[A-Za-z\u2019']+")

def title_case_headings(html):
    def fix(m):
        inner = m.group(2)
        parts = _re.split(r"(<[^>]+>)", inner)
        texts = [i for i, t in enumerate(parts) if not t.startswith("<")]
        plain = "".join(parts[i] for i in texts)
        tokens = [t for t in _WORD.findall(plain) if not t.startswith("&")]
        n_total = len(tokens); seen = [0]
        def is_last(mm, ws, tx):
            seen[0] += 1
            return seen[0] == n_total
        state = {"first": True, "prev_end": None, "tail": "", "is_last_word": is_last}
        for i in texts:
            seg = parts[i]
            new, last = [], 0
            for mm in _WORD.finditer(seg):
                w = mm.group(0)
                before = seg[last:mm.start()]
                new.append(before); last = mm.end()
                if w.startswith("&"):
                    new.append(w); continue
                state["tail"] = (state["tail"] + before)[-4:]
                after_stop = bool(_re.search(r"[.:?!]\s*$", state["tail"]))
                lastw = is_last(None, None, None)
                low = w.lower()
                if any(c.isupper() for c in w[1:]):
                    new.append(w)
                elif not state["first"] and not after_stop and not lastw and low in SMALL_WORDS:
                    new.append(low)
                else:
                    new.append(w[0].upper() + w[1:])
                state["first"] = False
                state["tail"] = (state["tail"] + w)[-4:]
            new.append(seg[last:])
            state["tail"] = (state["tail"] + seg[last:])[-4:]
            parts[i] = "".join(new)
        return m.group(1) + "".join(parts) + m.group(3)
    return _re.sub(r"(<h[1-3][^>]*>)(.*?)(</h[1-3]>)", fix, html, flags=_re.S)

if __name__ == "__main__":
    export_icons()
    for name, html in [("index.html", home), ("offerings.html", offerings), ("about.html", about), ("contact.html", contact)]:
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(nobreak_compounds(title_case_headings(html)))
    print("Built 4 pages and", len(ICONS), "icons")
