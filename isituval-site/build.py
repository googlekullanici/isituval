# Isı Tuval statik site üreticisi
# Bilgileri değiştirmek için SITE / MODELLER kısmını düzenleyip:  python3 build.py
import os, json
ROOT = os.path.dirname(os.path.abspath(__file__))

SITE = {
    "marka": "Isı Tuval",
    "telefon": "0 (554) 537 30 53",
    "tel_link": "+905545373053",
    "whatsapp": "905545373053",
    "katalog": "https://wa.me/c/905545373053",
    "eposta": "info@isituval.com.tr",     # TODO
    "adres": "Ankara",                    # TODO açık adres (mahalle, cadde, no, ilçe)
    "calisma": "Hafta içi 09:00 – 18:00",
    "instagram": "#", "facebook": "#",
}

MODELLER = [
    {"kod": "IT-300", "olcu": "50 × 100 cm", "watt": 300, "alan": "10", "img": "tablo-gece-deniz.jpg", "pop": False},
    {"kod": "IT-450", "olcu": "60 × 120 cm", "watt": 450, "alan": "15", "img": "tablo-gunbatimi.jpg", "pop": True},
    {"kod": "IT-600", "olcu": "70 × 140 cm", "watt": 600, "alan": "20", "img": "tablo-orman.jpg", "pop": False},
    {"kod": "IT-900", "olcu": "80 × 160 cm", "watt": 900, "alan": "30", "img": "tablo-geometrik.jpg", "pop": False},
]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

WA_SVG = '<svg viewBox="0 0 32 32"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.9-1.7l-.4-.3-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.8-3.8-1.8-6 0-5.9 4.9-10.6 10.9-10.6S26.9 9.9 26.9 15.8 22 26.4 16 26.4zm6-7.9c-.3-.2-1.9-1-2.2-1.1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.7s1.2 3.1 1.4 3.4c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'


def ic(name):
    P = {
        "zap": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>',
        "thermo": '<path d="M14 14.8V4a2 2 0 0 0-4 0v10.8a4 4 0 1 0 4 0z"/><path d="M12 11v6"/>',
        "image": '<rect x="3" y="4" width="18" height="16" rx="1.5"/><circle cx="9" cy="9.5" r="1.8"/><path d="m21 16-5-5-9 9"/>',
        "phone-app": '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/><path d="M9.5 9.5a3.5 3.5 0 0 1 5 0M8 7.5a6 6 0 0 1 8 0"/>',
        "leaf": '<path d="M20 4c-9 0-15 4.5-15 11.5 0 1.8.5 3.2 1.2 4.5"/><path d="M20 4c0 9-4.5 15-11.5 15-1.2 0-2.3-.2-3.3-.5"/><path d="M5 20c3-5 7-8.5 11-11"/>',
        "area": '<path d="M3 3h6M3 3v6M21 3h-6M21 3v6M3 21h6M3 21v-6M21 21h-6M21 21v-6"/><rect x="8" y="8" width="8" height="8" rx="1"/>',
        "factory": '<path d="M3 21V10l6 4V10l6 4V6h6v15z"/><path d="M7 17h2M12 17h2M17 17h2"/>',
        "palette": '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 2-.8 2-1.8 0-.5-.2-.9-.5-1.3-.3-.3-.5-.8-.5-1.2 0-1 .8-1.7 1.8-1.7H17a4 4 0 0 0 4-4c0-4.4-4-8-9-8z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
        "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.7 2.7L16.5 9"/>',
        "tool": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8V21h3.2l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.5 2.5-2.5-.6-.6-2.5z"/>',
        "partner": '<circle cx="8" cy="8" r="3"/><circle cx="16.5" cy="9" r="2.5"/><path d="M2.5 20a5.5 5.5 0 0 1 11 0M14 14.5a4.5 4.5 0 0 1 7.5 3.5"/>',
        "tag": '<path d="M3 12V3h9l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
        "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "phone": '<path d="M5 3h3.5l1.8 4.5-2.3 1.5a11 11 0 0 0 7 7l1.5-2.3L21 15.5V19a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="m3.5 6 8.5 7 8.5-7"/>',
    }
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">' + P[name] + '</svg>'

NAV = [("index.html", "Anasayfa"), ("hakkimizda.html", "Hakkımızda"), ("belgeler.html", "Belgelerimiz"),
       ("urunler.html", "Ürünlerimiz"), ("bayilik.html", "Bayimiz Olun"), ("yorumlar.html", "Yorumlar"), ("iletisim.html", "İletişim")]


def header(active):
    items = ""
    for href, label in NAV:
        cls = ' class="active"' if href == active else ""
        if href == "bayilik.html":
            items += f'<li class="dd"><a href="bayilik.html"{cls}>{label}</a><div class="dd-menu"><a href="bayilik.html#satis-ortagi">Satış ortağımız olun</a><a href="bayilik.html#kendi-markaniz">Kendi Markanıza Üretelim</a></div></li>'
        else:
            items += f'<li><a href="{href}"{cls}>{label}</a></li>'
    items += f'<li><a class="nav-wa" href="{wa("Merhaba, Isı Tuval hakkında bilgi ve sipariş almak istiyorum.")}" target="_blank" rel="noopener">WhatsApp Sipariş</a></li>'
    return f'''<header class="site"><div class="wrap">
<a class="logo" href="index.html"><b>ISI</b>TUVAL</a>
<button class="burger" aria-label="Menü">☰</button>
<nav class="main"><ul>{items}</ul></nav>
</div></header>'''


def footer():
    return f'''<footer><div class="top-footer"><div class="wrap"><div class="cols">
<div><h4>{SITE["marka"]}</h4><ul><li><a href="hakkimizda.html">Hakkımızda</a></li><li><a href="urunler.html">Ürünlerimiz</a></li><li><a href="yorumlar.html">Yorumlar</a></li><li><a href="bayilik.html">Bayimiz Olun</a></li><li><a href="iletisim.html">İletişim</a></li></ul></div>
<div><h4>Belgelerimiz</h4><ul><li><a href="belgeler.html#satis">Mesafeli Satış Sözleşmesi</a></li><li><a href="belgeler.html#kvkk">KVKK Aydınlatma Metni</a></li><li><a href="belgeler.html#gizlilik">Gizlilik Politikası</a></li><li><a href="belgeler.html#cerez">Çerez Politikası</a></li><li><a href="belgeler.html#iade">İade ve Değişim</a></li></ul></div>
<div><h4>İletişim</h4><ul><li>{SITE["adres"]}</li><li><a href="tel:{SITE["tel_link"]}">{SITE["telefon"]}</a></li><li><a href="{SITE["katalog"]}" target="_blank">WhatsApp Kataloğu</a></li><li><a href="mailto:{SITE["eposta"]}">{SITE["eposta"]}</a></li><li>{SITE["calisma"]}</li></ul></div>
</div><div class="copy"><span>© 2026 {SITE["marka"]}. Tüm hakları saklıdır.</span><span><a href="{SITE["instagram"]}">Instagram</a> · <a href="{SITE["facebook"]}">Facebook</a></span></div></div></div></footer>
<a class="wa" href="{wa("Merhaba, Isı Tuval hakkında bilgi almak istiyorum.")}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a>
<div class="cookie">Bu site çerezleri kullanmaktadır. Siteyi kullanmaya devam ederseniz, çerez kullanımını kabul etmiş olursunuz. <button class="btn">Kabul et</button></div>
<script>window.SITE={json.dumps({"whatsapp": SITE["whatsapp"]})};</script>
<script src="assets/js/yorumlar.js"></script><script src="assets/js/main.js"></script>'''


def wa(text):
    from urllib.parse import quote
    return f"https://wa.me/{SITE['whatsapp']}?text=" + quote(text)


def page(fname, title, desc, body):
    import re
    body = re.sub(r'href="#" data-order="([^"]+)"', lambda m: f'href="{wa("Merhaba, " + m.group(1) + " hakkında bilgi ve sipariş almak istiyorum.")}" target="_blank" rel="noopener"', body)
    html = f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="assets/img/hero-oda.jpg">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="assets/css/style.css"></head><body>
{header(fname)}
<main>{body}</main>
{footer()}
</body></html>'''
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)


def page_head(crumb, h1, lead):
    return f'<section class="page-head"><canvas class="net"></canvas><div class="wrap"><div class="crumb"><a href="index.html">Anasayfa</a> / {crumb}</div><h1>{h1}</h1><p>{lead}</p></div></section>'


def title(t, sub=""):
    return f'<div class="center"><h3 class="title">{t}</h3>' + (f'<p class="sub">{sub}</p>' if sub else "") + '</div>'


HAVLUPAN = {"kod": "Havlupan 50×80", "olcu": "50 × 80 cm", "watt": 400, "alan": "4–7", "fiyat": "5.000 TL"}

HAVLUPAN_SPECS = [
    ("Güç & Etki Alanı", "400 W · 4–7 m²"),
    ("Kontrol & Ekran", "Dahili dokunmatik dijital termostat ve zamanlayıcı"),
    ("Kişiye Özel Tasarım", "Kendi fotoğrafınız veya koleksiyon görselleriyle suya dayanıklı (IP54) özel baskı"),
    ("Gövde & Askı", "Hafif alüminyum gövde, paslanmaz çift havlu askı çubuğu, yatay veya dikey montaj"),
    ("Güvenlik & Garanti", "220–240 V standart priz, aşırı ısınma koruması, 3 yıl garanti"),
    ("Günlük Enerji Tüketimi", "Günde 4 saat kullanımda, termostat kontrolüyle ~0,58 kWh/gün"),
]


def havlupan(full=False):
    rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in HAVLUPAN_SPECS)
    spec = f'<table class="spec spec-v">{rows}</table>' if full else '<ul class="checks"><li>400 W · 4–7 m² banyolar için</li><li>Dokunmatik dijital termostat ve zamanlayıcı</li><li>Suya dayanıklı (IP54) kişiye özel baskı</li><li>Paslanmaz çift havlu askı çubuğu</li><li>Aşırı ısınma koruması · 3 yıl garanti</li></ul>'
    return f'''<div class="feature-prod"><div class="fp-img"><img src="assets/img/banyo.jpg" alt="Isı Tuval Havlupan banyo" loading="lazy"><span class="fp-badge">Banyo Serisi</span></div>
<div class="fp-body"><span class="eyebrow">Yeni Model</span><h3 class="title" style="margin-bottom:8px">Isı Tuval Havlupan 50x80 – Kompakt Banyo Modeli</h3><div class="price">{HAVLUPAN["fiyat"]}</div><p style="font-weight:600;color:var(--title);margin-bottom:10px">Küçük ve orta ölçekli banyolar (4–7 m²) için zarif tasarım.</p>
<p>Kapalıyken banyo duvarında şık bir sanat tablosu gibi durur; açıldığında kızılötesi (infrared) teknolojisiyle banyonuzu dakikalar içinde ısıtırken entegre çift askı çubuğuyla havlularınızı kuru ve sıcacık tutar.</p>
{spec}
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:18px"><a class="btn btn-red" href="#" data-order="Isı Tuval Havlupan 50x80 – Kompakt Banyo Modeli (5.000 TL)">Satın Al</a>{"" if full else '<a class="btn btn-primary" href="urunler.html#havlupan">Teknik Özellikler</a>'}</div></div></div>'''


def product_cards():
    out = ""
    for m in MODELLER:
        pop = " pop" if m["pop"] else ""
        out += f'''<div class="product{pop}"><img src="assets/img/{m["img"]}" alt="{m["kod"]} ısı tuval" loading="lazy"><div class="body">
<h3>{SITE["marka"]} {m["kod"]}</h3><div class="area">~{m["alan"]} m² <small>için</small></div>
<dl><dt>Ölçü</dt><dd>{m["olcu"]}</dd><dt>Maks. güç</dt><dd>{m["watt"]} W</dd><dt>Termostat</dt><dd>Dahili</dd><dt>Baskı</dt><dd>Size özel</dd></dl>
<a class="btn btn-red" href="#" data-order="{m["kod"]}">Satın Al</a></div></div>'''
    return out


CUSTOM_BOX = '<div class="custom-box"><div><h3>Alanınıza özel ölçü ve güç</h3><p>Listede olmayan bir metrekare mi? Salon, ofis, mağaza ya da depo — her alan için uygun güçte, istediğiniz ölçüde üretiyoruz.</p></div><div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-outline" href="#" data-order="Özel ölçü">Özel Teklif Al</a><a class="btn btn-outline" href="https://wa.me/c/905545373053" target="_blank">WhatsApp Kataloğu</a></div></div>'

GALLERY = [("tablo-gunbatimi.jpg", "Vadide Akşam", "Manzara"), ("tablo-gece-deniz.jpg", "Dağ Gölü", "Manzara"),
           ("tablo-orman.jpg", "Göl Kıyısı", "Klasik Tablo"), ("tablo-geometrik.jpg", "Köy Yolu", "Klasik Tablo"),
           ("tablo-renk-alanlari.jpg", "Yeşil Vadi", "Klasik Tablo"), ("tablo-suluboya.jpg", "Kır Evi", "Klasik Tablo")]


def gallery():
    return "".join(f'<figure><img src="assets/img/{i}" alt="{t}" loading="lazy"><figcaption>{t}<span>{c}</span></figcaption></figure>' for i, t, c in GALLERY)


def calc():
    opts = "".join(f'<option value="{m["watt"]}"{" selected" if m["pop"] else ""}>{m["kod"]} · {m["watt"]} W · ~{m["alan"]} m²</option>' for m in MODELLER) + '<option value="400">Havlupan 50×80 · 400 W · 4–7 m²</option>'
    return f'''<div class="calc" id="calc"><div><span class="eyebrow">Tüketim Hesaplayıcı</span><h2>Faturanıza etkisini kendiniz hesaplayın</h2>
<label for="c-model">Model</label><select id="c-model">{opts}</select>
<label for="c-hours">Günlük kullanım (saat)</label><input id="c-hours" type="number" min="1" max="24" value="8">
<label for="c-therm">Tahmini çalışma oranı (termostat kesmeleri)</label><select id="c-therm"><option value="1">Sürekli tam güç (%100)</option><option value="0.7" selected>Yalıtımı orta ev (~%70)</option><option value="0.5">Yalıtımlı ev (~%50)</option></select>
<label for="c-price">Elektrik birim fiyatı (TL/kWh) — faturanızdaki değeri girin</label><input id="c-price" type="number" step="0.01" value="3.50"></div>
<div class="calc-out"><small>Tahmini aylık maliyet</small><b id="c-month">—</b><small id="c-day"></small><p class="note">Hesap: güç (kW) × saat × çalışma oranı × birim fiyat. Gerçek tüketim yalıtım, dış sıcaklık ve termostat ayarına göre değişir.</p></div></div>'''


REVIEW_BLOCK = '''<div class="rating-sum" id="rating-sum"></div><div class="grid g3" id="reviews"></div>
<form class="review-form card form" id="review-form"><h3>Siz de değerlendirin</h3>
<div class="star-pick"><span>★</span><span>★</span><span>★</span><span>★</span><span>★</span></div>
<div class="row"><input name="ad" placeholder="Adınız" required><input name="sehir" placeholder="Şehriniz"></div>
<select name="model"><option>IT-300</option><option selected>IT-450</option><option>IT-600</option><option>IT-900</option><option>Havlupan 50x80</option><option>Özel ölçü</option></select>
<textarea name="metin" placeholder="Ürünle ilgili deneyiminiz: ısınma, tüketim, görünüm…" required></textarea>
<button class="btn btn-red" type="submit">Yorumu Gönder</button><small style="color:var(--text)">Yorumunuz WhatsApp üzerinden bize iletilir, onaylandıktan sonra yayınlanır.</small></form>'''

FAQ = [
    ("Isı Tuval nasıl ısıtır?", "Isı Tuval, uzak kızılötesi (Far-Infrared) ışınım yayar. Tıpkı güneş gibi, havayı üflemek yerine odadaki insanları, duvarları ve eşyaları doğrudan ısıtır. Bu yüzden havayı kurutmaz, toz kaldırmaz ve sessiz çalışır."),
    ("Hangi model bana uygun?", "Kabaca her 10 m² için yaklaşık 300 W yeterlidir; yalıtımı zayıf, tavanı yüksek veya köşe odalarda bir üst modeli öneriyoruz. Emin değilseniz WhatsApp'tan oda ölçünüzü yazın, birlikte seçelim. Listede olmayan alanlar için özel üretim yapıyoruz."),
    ("Kendi fotoğrafımı bastırabilir miyim?", "Evet. Aile fotoğrafı, logo, sanat eseri ya da hazır katalogdan bir görsel seçebilirsiniz. Siparişten sonra görseli WhatsApp veya e-posta ile göndermeniz yeterli."),
    ("Montajı zor mu?", "Paket içinde duvar askı aparatı ve bağlantı malzemeleri bulunur. Duvara asıp prize takmanız yeterlidir; önerilen montaj yüksekliği yerden 1–1,4 m'dir."),
    ("Teslimat ne kadar sürer?", "Katalog görselli ürünler yaklaşık 5 iş günü, kişiye özel baskılı ürünler yaklaşık 15 gün içinde kargoya verilir."),
    ("Uzaktan kontrol edebilir miyim?", "İsteğe bağlı akıllı priz ile telefonunuzdan açıp kapatabilir, zamanlama kurabilir ve tüketimi takip edebilirsiniz."),
]


def faq():
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)


SUPPORT = '''<section class="support"><div class="wrap"><h3 class="title">Yardıma İhtiyacınız Olduğunda Buradayız!</h3>
<p>Ürünlerimize sahip olan müşterilerimiz, dilediklerinde bizi arayarak ya da WhatsApp'tan yazarak destek alabilir. Özel talepleriniz için de bize her zaman ulaşabilirsiniz.</p>
<ul><li>WhatsApp üzerinden hızlı destek</li><li>Mesai saatlerinde telefon desteği</li><li>Kurulum ve kullanım yönlendirmesi</li></ul>
<a class="btn btn-primary" href="#" data-order="Isı Tuval ürünleri" style="margin-top:24px">WhatsApp'tan İletişime Geç</a></div></section>'''

# ---------- ANASAYFA ----------
home = f'''
<section class="banner"><canvas class="net"></canvas><div class="wrap">
<div><h1>Isınmak İçin Yüksek Bedeller Ödemeyin!</h1>
<p>Duvarınızda şık bir sanat eseri, odanızda güneş sıcaklığı. Isı Tuval, yeni nesil uzak kızılötesi (Far-Infrared) ısıtma teknolojisini dekoratif tablo tasarımıyla birleştirir. Yer kaplayan radyatörlere, havayı kurutan klimalara ve yüksek faturalara veda edin.</p>
<a class="btn btn-outline" href="#" data-order="Isı Tuval ürünleri">Satın Al</a> <a class="btn btn-outline" href="urunler.html" style="margin-left:8px;border-color:transparent">Modelleri İncele →</a></div>
<div class="circle"><img src="assets/img/hero-daire.jpg" alt="Duvarda asılı Isı Tuval"></div>
</div></section>

<section class="about"><div class="wrap"><div class="row">
<div><h3 class="title">Isı Tuval Nedir?</h3>
<p>Isı Tuval, uzak kızılötesi (Far-Infrared) teknolojisiyle çalışan, tablo görünümlü bir elektrikli ısıtıcıdır. Güneş ışığının ısıtma prensibiyle çalışır: havayı değil, odadaki insanları, duvarları ve eşyaları doğrudan ısıtır. Böylece ısı daha dengeli dağılır, hava kurumaz ve toz dolaşmaz.</p><p>İnce panel yapısı sayesinde duvarda yer kaplamaz; yüzeyine dilediğiniz görsel basıldığı için odanızın dekorunun bir parçası olur.</p>
<p>Amacımız; evlerde ve iş yerlerinde uygun maliyetli, sağlıklı ve şık ısınmayı herkes için erişilebilir kılmak. Bunu yaparken dürüst bilgilendirme ve satış sonrası ilgiyi işimizin merkezine koyuyoruz.</p>
<ul class="checks"><li>Dahili termostat ile ayarladığınız sıcaklığı korur</li><li>Duvara asıp prize takmanız yeterli</li><li>Güneş enerjisi sistemleriyle de kullanılabilir</li></ul></div>
<div class="media"><img src="assets/img/hero-oda.jpg" alt="Isı Tuval oda görünümü"></div>
</div>
<div class="media-row"><img src="assets/img/ic-1.jpg" alt="Isı Tuval salon"><img src="assets/img/ic-2.jpg" alt="Isı Tuval oturma odası"></div>
</div></section>

<section class="bg-light"><div class="wrap center">
{title("Isı Tuval'in Avantajları Nelerdir?", "Düşük ücretle, sevdiklerinizin resmine bakarak ısının!")}
<div class="grid g3">
<div class="box-wrap"><div class="pic">{ic("zap")}</div><h4>Düşük Enerji Tüketimi</h4><p>Termostat oda ısınınca gücü keser; her metrekare için doğru model seçildiğinde faturanız sizi üzmez.</p></div>
<div class="box-wrap"><div class="pic">{ic("thermo")}</div><h4>70°C'ye Kadar Ulaşan Isıyla Konforu Hissedin!</h4><p>55–70 °C yüzey sıcaklığı ve geniş panel yüzeyiyle ısıyı odaya eşit ve hızlı yayar.</p></div>
<div class="box-wrap"><div class="pic">{ic("image")}</div><h4>Hayalinizdeki Tasarımı Gerçeğe Dönüştürün!</h4><p>Aile fotoğrafınız, logonuz ya da katalogdan seçtiğiniz bir eser — istediğiniz görseli basıyoruz.</p></div>
<div class="box-wrap"><div class="pic">{ic("phone-app")}</div><h4>Uzaktan Yönetin</h4><p>İsteğe bağlı akıllı priz ile eve gelmeden odanızı ısıtın, zamanlama kurun, tüketimi takip edin.</p></div>
<div class="box-wrap"><div class="pic">{ic("leaf")}</div><h4>Sağlığınız İçin Sıcak, Enerjiniz İçin Verimli!</h4><p>Uzak kızılötesi ısı havayı kurutmaz; fan ve yanma olmadığı için toz dolaşmaz, oksijen tüketmez.</p></div>
<div class="box-wrap"><div class="pic">{ic("area")}</div><h4>Her Metrekareye Uygun Model</h4><p>10 m²'lik odadan salona, ofise, mağazaya; alanınıza uygun güçte ve ölçüde üretim.</p></div>
</div></div></section>

<section><div class="wrap">{title("Ürünlerimiz", "Alanınıza uygun modeli seçin")}
<div class="products">{product_cards()}</div>{CUSTOM_BOX}</div></section>

<section class="bg-light"><div class="wrap">{havlupan()}</div></section>

<section><div class="wrap">{title("Müşteri Yorumları", "Kullananlar ne diyor?")}{REVIEW_BLOCK}</div></section>
{SUPPORT}'''
page("index.html", "Isı Tuval | Tablo Görünümlü Tasarruflu Elektrikli Isıtıcı", "Duvarınızda şık bir sanat eseri, odanızda güneş sıcaklığı. Uzak kızılötesi (Far-Infrared) teknolojili, tablo görünümlü, düşük tüketimli ısıtıcı.", home)

# ---------- HAKKIMIZDA ----------
about = page_head("Hakkımızda", "Hakkımızda", "Isı Tuval; evlerde, ofislerde ve iş yerlerinde uygun maliyetli, şık ve sağlıklı ısınma için geliştirilmiş tablo görünümlü ısıtıcılar üretir.") + f'''
<section class="about"><div class="wrap"><div class="row"><div class="prose">
<h3 class="title">Biz Kimiz?</h3><p>{SITE["adres"]} merkezli ekibimizle, yüksek ısınma maliyetlerine pratik bir çözüm sunmak için yola çıktık. Amacımız, duvarda yer kaplamayan, göze hoş gelen ve faturayı yormayan bir ısıtıcıyı herkes için erişilebilir kılmak.</p>
<h3>Misyonumuz</h3><p>Dürüst bilgilendirme, kaliteli üretim ve satış sonrası ilgiyle; müşterilerimizin ihtiyacına en uygun modeli birlikte seçmek.</p>
<h3>Vizyonumuz</h3><p>Isınmayı sadece bir ihtiyaç değil, yaşam alanının estetik bir parçası hâline getiren markalardan biri olmak.</p></div>
<div class="media"><img src="assets/img/ic-1.jpg" alt="Isı Tuval salon"></div></div></div></section>
<section class="bg-light"><div class="wrap"><div class="grid g4">
<div class="box-wrap"><div class="pic">{ic("factory")}</div><h4>Yerli Üretim</h4><p>Üretim ve baskı süreçlerini kendimiz yönetiyoruz.</p></div>
<div class="box-wrap"><div class="pic">{ic("palette")}</div><h4>Kişiye Özel</h4><p>Her ürün istediğiniz görselle hazırlanabilir.</p></div>
<div class="box-wrap"><div class="pic">{ic("check")}</div><h4>Doğru Model</h4><p>İhtiyacınızdan büyük ya da küçük model satmayız.</p></div>
<div class="box-wrap"><div class="pic">{ic("tool")}</div><h4>Satış Sonrası</h4><p>Kurulum ve kullanımda yanınızdayız.</p></div>
</div></div></section>{SUPPORT}'''
page("hakkimizda.html", "Hakkımızda | Isı Tuval", "Isı Tuval hakkında: misyonumuz, vizyonumuz ve üretim anlayışımız.", about)

# ---------- ÜRÜNLER ----------
rows = "".join(f'<tr><td><b>{m["kod"]}</b></td><td>{m["olcu"]}</td><td>{m["watt"]} W</td><td>~{m["alan"]} m²</td></tr>' for m in MODELLER)
prods = page_head("Ürünlerimiz", "Ürünlerimiz", "Tablo görünümlü, tasarruflu elektrikli ısıtıcılar. Her metrekareye bir model; listede olmayan alanlar için özel üretim.") + f'''
<section><div class="wrap"><div class="products">{product_cards()}</div>{CUSTOM_BOX}</div></section>
<section class="bg-light" id="havlupan"><div class="wrap">{havlupan(full=True)}</div></section>
<section><div class="wrap"><h3 class="title">Model Karşılaştırma</h3>
<table class="spec"><thead><tr><th>Model</th><th>Ölçü</th><th>Maks. güç</th><th>Önerilen alan*</th></tr></thead><tbody>{rows}<tr><td><b>Havlupan</b> · 5.000 TL</td><td>50 × 80 cm</td><td>400 W</td><td>4–7 m² (banyo)</td></tr><tr><td><b>Özel</b></td><td>İsteğe göre</td><td>İhtiyaca göre</td><td>Her m²</td></tr></tbody></table>
<p style="font-size:.88rem;margin-top:10px">* Önerilen alan; yalıtım, tavan yüksekliği ve dış sıcaklığa göre değişebilir. Emin değilseniz bize oda ölçünüzü yazın.</p>
<div class="grid g2" style="margin-top:40px">
<div class="card"><h3>Tüm modellerde ortak</h3><ul class="checks"><li>Dahili termostat</li><li>55–70 °C yüzey sıcaklığı</li><li>Duvar askı aparatı ve bağlantı malzemeleri</li><li>İstediğiniz görselle yüzey baskısı</li><li>Güneş enerjisi sistemleriyle uyum</li></ul></div>
<div class="card"><h3>Teslimat ve kurulum</h3><ul class="checks"><li>Katalog görselli ürün: ~5 iş günü</li><li>Kişiye özel baskı: ~15 gün</li><li>Önerilen montaj yüksekliği: 1–1,4 m</li><li>İsteğe bağlı akıllı priz ile uzaktan kontrol</li></ul></div>
</div></div></section>
<section class="bg-light"><div class="wrap">{calc()}</div></section>
<section><div class="wrap">{title("Tasarım Kataloğu", "Katalogdan seçin ya da kendi görselinizi gönderin")}<div class="gallery">{gallery()}</div></div></section>
<section class="bg-light"><div class="wrap" style="max-width:860px">{title("Sık Sorulan Sorular")}<div class="faq">{faq()}</div></div></section>'''
page("urunler.html", "Ürünlerimiz | Isı Tuval", "Isı Tuval modelleri: 10 m²'den 30 m² ve üzerine, özel ölçü seçenekleriyle tablo görünümlü ısıtıcılar.", prods)

# ---------- BAYİLİK ----------
dealer = page_head("Bayimiz Olun", "Bayimiz Olun", "Bölgenizde Isı Tuval satış ortağı olun ya da kendi markanız için üretim yapalım.") + f'''
<section><div class="wrap grid g2">
<div class="card" id="satis-ortagi"><div class="ic">{ic("partner")}</div><h3>Satış Ortağımız Olun</h3><p>Mağazanız, e-ticaret siteniz ya da bayi ağınız varsa; avantajlı bayi fiyatları, tanıtım görselleri ve teknik destekle Isı Tuval'i bölgenizde satın.</p><ul class="checks"><li>Bayiye özel fiyatlandırma</li><li>Ürün fotoğrafı ve tanıtım içerikleri</li><li>Hızlı tedarik ve kargo</li></ul></div>
<div class="card" id="kendi-markaniz"><div class="ic">{ic("tag")}</div><h3>Kendi Markanıza Üretelim</h3><p>Kendi logonuz, ambalajınız ve tasarımlarınızla tablo ısıtıcı satmak isteyen firmalar için fason üretim yapıyoruz.</p><ul class="checks"><li>Markanıza özel etiket ve kutu</li><li>Özel ölçü ve güç seçenekleri</li><li>Toplu sipariş avantajı</li></ul></div>
</div></section>
<section class="bg-light"><div class="wrap" style="max-width:760px"><div class="card"><h3>Başvuru Formu</h3><p style="margin-bottom:18px">Form bilgileriniz WhatsApp üzerinden bize iletilir.</p>
<form class="form" data-wa="Bayilik başvurusu">
<div class="row"><input name="ad" data-label="Ad Soyad" placeholder="Ad Soyad" required><input name="firma" data-label="Firma" placeholder="Firma adı"></div>
<div class="row"><input name="tel" data-label="Telefon" placeholder="Telefon" required><input name="sehir" data-label="Şehir" placeholder="Şehir"></div>
<select name="tur" data-label="Başvuru türü"><option>Satış ortaklığı</option><option>Kendi markama üretim</option></select>
<textarea name="mesaj" data-label="Mesaj" placeholder="Kısaca kendinizden ve hedeflerinizden bahsedin"></textarea>
<button class="btn btn-red" type="submit">Başvuruyu Gönder</button></form></div></div></section>'''
page("bayilik.html", "Bayimiz Olun | Isı Tuval", "Isı Tuval satış ortaklığı ve kendi markanıza üretim başvurusu.", dealer)

# ---------- YORUMLAR ----------
rev = page_head("Yorumlar", "Müşteri Yorumları", "Isı Tuval kullanan müşterilerimizin deneyimleri. Siz de puan verip yorumunuzu paylaşabilirsiniz.") + f'<section class="bg-light"><div class="wrap">{REVIEW_BLOCK}</div></section>'
page("yorumlar.html", "Müşteri Yorumları | Isı Tuval", "Isı Tuval müşteri yorumları ve puanları.", rev)

# ---------- İLETİŞİM ----------
contact = page_head("İletişim", "İletişim", "Model seçimi, sipariş, özel tasarım veya bayilik — size en kısa sürede dönüş yapalım.") + f'''
<section><div class="wrap grid g2">
<div class="grid" style="align-content:start">
<div class="card"><div class="ic">{ic("pin")}</div><h3>Adres</h3><p>{SITE["adres"]}</p></div>
<div class="card"><div class="ic">{ic("phone")}</div><h3>Telefon / WhatsApp</h3><p><a href="tel:{SITE["tel_link"]}">{SITE["telefon"]}</a><br>{SITE["calisma"]}<br><a href="{SITE["katalog"]}" target="_blank" style="color:var(--red);font-weight:600">WhatsApp ürün kataloğunu aç →</a></p></div>
<div class="card"><div class="ic">{ic("mail")}</div><h3>E-posta</h3><p><a href="mailto:{SITE["eposta"]}">{SITE["eposta"]}</a></p></div>
</div>
<div class="card"><h3>Mesaj Gönderin</h3><p style="margin-bottom:18px">Mesajınız WhatsApp üzerinden bize iletilir.</p>
<form class="form" data-wa="Isı Tuval web sitesi mesajı">
<div class="row"><input name="ad" data-label="Ad Soyad" placeholder="Ad Soyad" required><input name="tel" data-label="Telefon" placeholder="Telefon" required></div>
<div class="row"><input name="sehir" data-label="Şehir" placeholder="Şehir"><input name="m2" data-label="Isıtılacak alan (m²)" placeholder="Isıtılacak alan (m²)"></div>
<select name="konu" data-label="Konu"><option>Sipariş / fiyat</option><option>Özel tasarım</option><option>Özel ölçü</option><option>Bayilik</option><option>Teknik destek</option></select>
<textarea name="mesaj" data-label="Mesaj" placeholder="Mesajınız" required></textarea>
<button class="btn btn-red" type="submit">Gönder</button></form></div>
</div></section>
<section style="padding-top:0"><div class="wrap"><iframe title="Harita" src="https://www.google.com/maps?q={SITE["adres"].replace(" ", "+")}&output=embed" style="width:100%;height:380px;border:0;border-radius:8px" loading="lazy"></iframe></div></section>'''
page("iletisim.html", "İletişim | Isı Tuval", "Isı Tuval iletişim bilgileri: adres, telefon, WhatsApp ve e-posta.", contact)

# ---------- BELGELER ----------
docs = page_head("Belgelerimiz", "Belgelerimiz", "Yasal metinler ve politikalar.") + f'''
<section><div class="wrap prose" style="max-width:860px">
<p style="background:#fff3f3;border:1px solid #f3caca;padding:14px 18px;border-radius:8px"><b>Not:</b> Aşağıdaki metinler yer tutucudur. Yayından önce firmanızın bilgileriyle, tercihen bir hukukçu kontrolünde güncelleyin.</p>
<h3 id="satis">Mesafeli Satış Sözleşmesi</h3><p>Satıcı: {SITE["marka"]} — {SITE["adres"]}. Bu bölüme 6502 sayılı Tüketicinin Korunması Hakkında Kanun ve Mesafeli Sözleşmeler Yönetmeliği'ne uygun sözleşme metninizi ekleyin.</p>
<h3 id="kvkk">KVKK Aydınlatma Metni</h3><p>6698 sayılı Kişisel Verilerin Korunması Kanunu kapsamında, veri sorumlusu olarak {SITE["marka"]}, iletişim ve sipariş formları aracılığıyla paylaştığınız ad, telefon ve adres bilgilerini yalnızca talebinizi yanıtlamak ve siparişinizi teslim etmek amacıyla işler.</p>
<h3 id="gizlilik">Gizlilik Politikası</h3><p>Kişisel bilgileriniz üçüncü kişilerle, yasal zorunluluklar ve kargo teslimatı dışında paylaşılmaz.</p>
<h3 id="cerez">Çerez Politikası</h3><p>Bu site yalnızca çerez tercihinizi hatırlamak için tarayıcınızda küçük bir kayıt tutar. Harita ve yazı tipleri gibi üçüncü taraf hizmetler kendi çerezlerini kullanabilir.</p>
<h3 id="iade">İade ve Değişim</h3><p>Standart ürünlerde teslimattan itibaren 14 gün içinde cayma hakkınız vardır. Kişiye özel baskılı ürünler, Mesafeli Sözleşmeler Yönetmeliği gereği cayma hakkı kapsamı dışındadır.</p>
</div></section>'''
page("belgeler.html", "Belgelerimiz | Isı Tuval", "Isı Tuval yasal metinleri: mesafeli satış, KVKK, gizlilik ve çerez politikası.", docs)
print("built")
