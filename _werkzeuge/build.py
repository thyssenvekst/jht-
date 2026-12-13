#!/usr/bin/env python3
"""Erzeugt alle Seiten der Website John-Henry Thyssen als statisches HTML.

Aufruf im Projektordner:  python3 -I _werkzeuge/build.py
- Seiten: index, work (+3 Case Studies), about, services, contact, impressum, datenschutz, 404
- Projekt-Demos unter projects/: fügt einen Konzept-Hinweis ein (idempotent) und
  sperrt Formulare. Die Originale unter Akquise/entwuerfe bleiben unberührt.
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
YEAR = "2026"

# Projekte vorübergehend ausgeblendet: False blendet Selected Work, Work-Seite, Case Studies und
# Demo-Links aus. Die Dateien (projects/, work/, assets/img/work/) bleiben im Projektordner erhalten.
SHOW_WORK = False

NAV = [("", "Home"), ("work/" if SHOW_WORK else "work/neomentric/", "Work"), ("about/", "About"), ("services/", "Services"), ("contact/", "Contact")]

# Einzige echte, abgeschlossene Referenz (Fakten aus dem Build neomentric-neu-v10 und der Live-Seite, Stand 30.11.2026)
NEO = {
    "slug": "neomentric", "img": "neomentric", "no": "01", "name": "Neomentric", "url": "https://neomentric.com/",
    "sector": "Training und Coaching", "place": "München", "short": "Training und Coaching · München",
    "lead": "Ein neuer Webauftritt für neomentric aus München – Spezialisten für Personal- und Organisationsentwicklung, Change-Management und gesundes Arbeiten. Die Website ist fertig und unter neomentric.com online.",
    "intro": "Die Seite stellt Themen, Services, Coaching-Angebote und das Team übersichtlich vor und führt Besucher ohne Umwege zum Kontakt oder zur Online-Terminbuchung.",
    "ideas": [
        ("Klare Themenstruktur", "Drei Schwerpunkte – Gesundes Arbeiten, Change-Management und Personalentwicklung – mit eigenen Unterseiten, dazu Coaching, Services, Team und News."),
        ("Ruhige, markentreue Gestaltung", "Das Rot der Marke als Akzent, Dosis für Überschriften und PT Sans für Text. Großzügige Bildflächen und klare Abschnitte führen durch die Seite."),
        ("Schlanke Technik", "Statisches HTML und CSS ohne Framework und ohne Baukasten. Nur wenige Zeilen JavaScript für Menü und Einblendungen."),
        ("Schnelle Ladezeiten", "Schriften liegen auf dem eigenen Server, Bilder sind als WebP optimiert. Es gibt kein Tracking und keine Analyse-Dienste von Drittanbietern."),
        ("SEO-Grundlagen", "Eigene Seitentitel und Beschreibungen, strukturierte Daten nach schema.org, Sitemap und robots.txt."),
        ("Mobil und buchbar", "Responsives Layout mit eigenem Menü für das Smartphone; Coaching-Termine lassen sich direkt online buchen."),
    ],
    "views": {"s1": "Startseite – Expertise", "s2": "Startseite – Services", "s3": "Startseite – Arbeitsweise",
              "mobile": "Startseite, Smartphone", "full": "Startseite, vollständiger Verlauf"},
    "full_h": 5146,
    "client": "neomentric, München", "pages": "Rund 30 Seiten", "tech": "HTML, CSS, wenig JavaScript", "domain": "neomentric.com",
    "title": "Neomentric – Referenz – John-Henry Thyssen, Webdesign München",
    "desc": "Referenz Neomentric: neue Website für ein Münchner Team für Training und Coaching – schlank umgesetzt, mobil optimiert, mit SEO-Grundlagen. Online unter neomentric.com.",
}

# Zweite echte Referenz (Fakten aus dem Build actiself-neu-28 und der Live-Seite, Stand 13.12.2026)
ACTI = {
    "slug": "actiself", "img": "actiself", "no": "02", "name": "actiself", "url": "https://actiself.com/",
    "sector": "App für mentale Gesundheit", "place": "", "short": "Gesundheits-App · Website in drei Sprachen",
    "lead": "Die Website zur App actiself, die bei Stress und Überlastung unterstützt – mit 42 Übungen in sechs Wochen, entwickelt mit Fachleuten des Max-Planck-Instituts für Psychiatrie. Die Website ist fertig und unter actiself.com online.",
    "intro": "Die Seite erklärt das Programm, zeigt echte Ansichten der App, stellt die zugrunde liegende Studie vor und führt in vier Schritten zum Start – mit direktem Weg in den App Store.",
    "ideas": [
        ("Klare Erzählung", "Die Startseite führt Schritt für Schritt: vom Thema Stress über die vier Bereiche und das Sechs-Wochen-Programm bis zur Studie und zum Start in vier Schritten."),
        ("Ruhige Gestaltung", "Schibsted Grotesk und Source Serif 4, großzügige Fotografie und ein Wechsel aus hellen und dunklen Flächen."),
        ("Die App im Mittelpunkt", "Originalansichten zeigen, wie actiself auf dem iPhone aussieht. Der Weg in den App Store ist über die Navigation jederzeit erreichbar."),
        ("Drei Sprachen", "Deutsch, Englisch und Französisch mit eigenen Seiten und hreflang-Verweisen für Suchmaschinen."),
        ("Schlanke Technik", "Statisches HTML und CSS, rund 11 KB JavaScript, Schriften auf dem eigenen Server und kein Tracking."),
        ("SEO-Grundlagen", "Eigene Seitentitel und Beschreibungen, strukturierte Daten, Sitemap, robots.txt und llms.txt."),
    ],
    "views": {"s1": "Startseite – Vier Bereiche", "s2": "Startseite – Studie", "s3": "Startseite – Programm",
              "mobile": "Startseite, Smartphone", "full": "Startseite, vollständiger Verlauf"},
    "full_h": 5200,
    "client": "actiself", "pages": "Rund 20 Seiten in Deutsch, Englisch und Französisch", "tech": "HTML, CSS, wenig JavaScript", "domain": "actiself.com",
    "title": "actiself – Referenz – John-Henry Thyssen, Webdesign München",
    "desc": "Referenz actiself: Website zur App für mentale Gesundheit, in drei Sprachen, schlank umgesetzt, mobil optimiert, mit SEO-Grundlagen. Online unter actiself.com.",
}
REFS = [NEO, ACTI]

PROJECTS = [
    {
        "slug": "fbc", "img": "fbc", "no": "01",
        "name": "Finanz & Bau Concept", "full": "Finanz & Bau Concept Immobilien",
        "sector": "Immobilienmakler", "place": "Olching", "short": "Immobilien · Olching",
        "pages": "15 Seiten",
        "tech": "HTML, CSS, JavaScript – ohne Bibliotheken",
        "lead": "Ein fotografiegeführter Auftritt für einen inhabergeführten Immobilienmakler im Münchner Westen: echte Objekte im Vollbild, ein klares Objektregister und eine ruhige, sachliche Typografie.",
        "intro": "Das Konzept ordnet die Inhalte der bestehenden Website neu – aktuelle Angebote, Neubau über Bauträger, Bestandsimmobilien, Grundstücke, Verkauf und Vermittlung sowie die Region.",
        "teaser": "Vollbild-Fotografie echter Objekte, ein filterbares Objektregister und Farben aus dem Firmenzeichen.",
        "ideas": [
            ("Fotografie im Mittelpunkt", "Jede Seite beginnt mit einem Vollbild echter Objekte aus Referenzen und Angeboten des Büros. Titel und Einleitung stehen im Bild, die Navigation liegt transparent darüber und wird beim Scrollen hell."),
            ("Wechselnde Kompositionen", "Die Startseite reiht unterschiedliche Bildfolgen: ein Angebot groß mit überlappendem Infofeld, ein Paar aus Foto und Farbfeld mit dem Zitat des Inhabers, Geschäftsbereiche als randlose Bildflächen."),
            ("Farben aus dem Firmenzeichen", "Signalrot und Schiefergrau stammen aus dem Logo, ergänzt um einen warmen Kalksteinton als ruhige Grundfläche."),
            ("Typografie", "Newsreader für Überschriften, Schibsted Grotesk für Text und gesperrte Versal-Labels, eckige Knöpfe in Versalien."),
            ("Objektregister mit Filter", "Alle 17 Angebote (Stand 28.11.2026) als Register, filterbar nach Grundstücken, Häusern und Wohnungen und direkt verlinkbar."),
            ("Ohne Fremddienste", "Keine Cookies, kein Tracking, keine externen Schriften oder Skripte. Alle Seiten geprüft zwischen 375 und 1440 Pixel Breite."),
        ],
        "views": {
            "s1": "Startseite – aktuelle Angebote", "s2": "Startseite – Geschäftsbereiche", "s3": "Startseite – Team und Region",
            "mobile": "Startseite, Smartphone", "full": "Startseite, vollständiger Verlauf",
        },
    },
    {
        "slug": "pimperl", "img": "pimperl", "no": "02",
        "name": "Pimperl Bad & Design", "full": "W. Pimperl Bad & Design",
        "sector": "Bad, Heizung, Elektro", "place": "München-Schwabing", "short": "Bad, Heizung, Elektro · München",
        "pages": "22 Seiten",
        "tech": "HTML, CSS, JavaScript; Formular für PHP vorbereitet",
        "lead": "Ein Meisterbetrieb für Bad, Heizung und Elektro aus Schwabing – neu geordnet als bildstarker Auftritt mit sieben gleichrangigen Leistungsbereichen und einem kurzen Weg zur Anfrage.",
        "intro": "Grundlage sind Inhalte und Fotos der bestehenden Website: Leistungen, Geschichte, Team, Kundenstimmen, Galerie und häufige Fragen.",
        "teaser": "Farben aus dem Logo, ein klares Leistungsverzeichnis und Kontakt, der auf jedem Bildschirm in Reichweite bleibt.",
        "ideas": [
            ("Farben aus dem Logo", "Limette und Blau direkt aus der Logodatei gemessen, dazu ein Nachtblau für dunkle Flächen und Kalksteintöne aus den Fliesen eigener Projekte."),
            ("Schriftpaar", "Jost für Überschriften und Bedienelemente, EB Garamond für Fließtext – beide selbst gehostet."),
            ("Bühne mit Auszeichnungen", "Vollbild mit großer, leichter Überschrift; die Auszeichnungen des Betriebs stehen als schwarze Blöcke im Bild."),
            ("Kontakt in Reichweite", "Ab 1024 Pixel Breite eine feste Kontaktleiste am rechten Rand, auf dem Smartphone eine Aktionsleiste für Anruf und Anfrage."),
            ("Leistungen als Datenblatt", "Alle sieben Bereiche gleichrangig; technische Leistungen mit Schwerpunkten, Projektbildern und zuständigen Ansprechpartnern."),
            ("Galerie und FAQ", "17 eigene Projektbilder als filterbares Mosaik und 21 Fragen in fünf Themen."),
        ],
        "views": {
            "s1": "Startseite – Bäder", "s2": "Startseite – Familienbetrieb", "s3": "Startseite – Heizung",
            "mobile": "Startseite, Smartphone", "full": "Startseite, vollständiger Verlauf",
        },
    },
    {
        "slug": "uta-di-simone", "img": "uta", "no": "03",
        "name": "Uta Di Simone", "full": "Uta Di Simone, Architekturbüro für Hochbau",
        "sector": "Architekturbüro für Hochbau", "place": "München", "short": "Architektur · München",
        "pages": "Einseitiger Auftritt",
        "tech": "HTML, CSS, JavaScript in einer Datei",
        "lead": "Ein ruhiger, bildgeführter Auftritt für ein Münchner Architekturbüro: großformatige Projektfotografie, wenige präzise Angaben und ein Projektindex, der sich filtern und durchsuchen lässt.",
        "intro": "Der Entwurf ist als einseitiger Auftritt angelegt. Projekte, Texte und Fotos stammen von der bestehenden Website des Büros.",
        "teaser": "Großformatige Projektfotografie, ein Wechsel aus hellen und dunklen Flächen und ein durchsuchbarer Projektindex.",
        "ideas": [
            ("Immersiver Einstieg", "Projektfotos füllen den ersten Bildschirm, ergänzt um wenige präzise Angaben zu Ort und Bauaufgabe."),
            ("Hell und dunkel im Wechsel", "Dunkle Bildflächen und helle Textflächen wechseln sich ab; Helvetica als einzige Schrift, ein Signalrot als einziger Akzent."),
            ("Projektindex", "Ein dunkler Index mit Filtern und Suchzeile macht alle Projekte schnell auffindbar."),
            ("Editorialer Projektstrom", "Asymmetrisch gesetzte Bilder mit Metadaten; einzelne Projekte großformatig mit überlagertem Titel."),
            ("Zurückhaltung", "Bildführung und Typografie orientieren sich an den Websites internationaler Architekturbüros: wenig Text, viel Raum für die Bauten."),
        ],
        "views": {
            "s1": "Projektstrom", "s2": "Großformatige Projektinszenierung", "s3": "Projektindex",
            "mobile": "Einstieg, Smartphone", "full": "Vollständiger Seitenverlauf",
        },
    },
]

E = html.escape

MAIL = "info@jht-webdesign.com"
MAIL_LINK = f'<a class="mail" href="mailto:{MAIL}">{MAIL}</a>'
# Pfeil nach rechts oben als Zeichnung (das Zeichen U+2197 wird auf iOS als Emoji dargestellt)
NE = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4.5 15.5 15.5 4.5M6.5 4.5h9v9"/></svg>'

HEAD_SCRIPT = """<script>(function(d){var c=d.classList;c.add('js');var m=window.matchMedia&&matchMedia('(prefers-reduced-motion: no-preference)').matches;if(m)c.add('motion');var f=null;try{f=sessionStorage.getItem('jht-pt')}catch(x){}var h=false;if(m&&d.hasAttribute('data-intro')){var P=window.performance||{},ne=P.getEntriesByType?P.getEntriesByType('navigation')[0]:null,t=ne?ne.type:(P.navigation&&P.navigation.type===1?'reload':P.navigation&&P.navigation.type===2?'back_forward':'navigate'),l=document.querySelector('link[rel=home]'),r=document.referrer||'';h=t==='reload'||(t==='navigate'&&!f&&!(l&&r.indexOf(l.href)===0))}if(h)c.add('intro-on');if(f){if(m&&!h)c.add('pt-in');else try{sessionStorage.removeItem('jht-pt')}catch(x){}}setTimeout(function(){if(!window.JHT){c.remove('motion','intro-on','pt-in')}},3000)})(document.documentElement);</script>"""


def img(src, alt, w, h, cls="", lazy=True, srcset=None, sizes=None, attrs=""):
    s = f'<img src="~/assets/img/work/{src}" alt="{E(alt)}" width="{w}" height="{h}"'
    if srcset:
        s += f' srcset="{srcset}" sizes="{sizes or "100vw"}"'
    if cls:
        s += f' class="{cls}"'
    s += ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    return s + attrs + ">"


def hero_img(p, alt, lazy=True, sizes="(max-width: 900px) 100vw, 90vw"):
    k = p["img"]
    return img(f"{k}-hero-2000.jpg", alt, 2000, 1250, lazy=lazy,
               srcset=f"~/assets/img/work/{k}-hero-1000.jpg 1000w, ~/assets/img/work/{k}-hero-2000.jpg 2000w", sizes=sizes)


def portrait(label_top="Porträt", cls=""):
    return f"""<div class="portrait__in{(' ' + cls) if cls else ''}" role="img" aria-label="Platzhalter für das Porträt von John-Henry Thyssen">
      <span class="crop crop--tl"></span><span class="crop crop--tr"></span><span class="crop crop--bl"></span><span class="crop crop--br"></span>
      <span class="portrait__top">{label_top}</span><span class="portrait__cross"></span>
      <span class="portrait__meta"><span><b>John-Henry Thyssen</b>Foto folgt</span><span>4 : 5</span></span>
    </div>"""


def header(current):
    links = []
    mlinks = []
    for i, (href, label) in enumerate(NAV):
        cur = ' aria-current="page"' if href == current else ""
        links.append(f'<a href="~/{href}"{cur}><span class="roll"><span>{label}</span></span></a>')
        mlinks.append(f'<li><a href="~/{href}"{cur}><small>0{i + 1}</small>{label}</a></li>')
    return f"""<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="hd" id="top">
  <a class="brand" href="~/" aria-label="John-Henry Thyssen – Startseite"><span>J</span><span class="bx">ohn-</span><span>H</span><span class="bx">enry&nbsp;</span><span>T</span><span class="bx">hyssen</span></a>
  <nav class="nav" aria-label="Hauptnavigation">{''.join(links)}</nav>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mnav"><span class="menu-btn__t">Menü</span><i aria-hidden="true"></i></button>
</header>
<div class="mnav" id="mnav">
  <nav aria-label="Hauptnavigation mobil"><ol>{''.join(mlinks)}</ol></nav>
  <div class="mnav__foot t-label"><span>Webdesign aus München</span>{MAIL_LINK}</div>
</div>"""


def footer():
    nav = "".join(f'<li><a href="~/{h}">{l}</a></li>' for h, l in NAV)
    return f"""<footer class="ft" data-header="dark">
  <div class="ft__grid">
    <div class="ft__id"><b>John-Henry Thyssen</b><span>Webdesign und Webentwicklung aus München</span>{MAIL_LINK}</div>
    <nav class="ft__nav" aria-label="Fußnavigation"><ul>{nav}</ul></nav>
    <ul class="ft__legal"><li><a href="~/impressum/">Impressum</a></li><li><a href="~/datenschutz/">Datenschutz</a></li><li><a href="#top" data-no-pt>Nach oben ↑</a></li></ul>
  </div>
  <div class="ft__mark" aria-hidden="true"><span>J</span><span>H</span><span>T</span></div>
  <div class="ft__base"><span>© {YEAR} John-Henry Thyssen</span><span>Schnell. Sicher. Stylisch.</span></div>
</footer>"""


def close_section(idx="Kontakt"):
    return f"""<section class="close wrap" aria-labelledby="close-h">
  <div class="sec-head"><p class="sec-head__idx t-label">{idx}</p><p class="sec-head__aside t-label mute">Erstgespräch in München</p></div>
  <h2 class="close__title" id="close-h"><a href="~/contact/"><span data-split>Neues</span> <span class="nw"><span data-split>Projekt?</span><span class="arr" aria-hidden="true">{NE}</span></span></a></h2>
  <div class="close__grid">
    <p class="t-lead" data-reveal>Erzählen Sie mir von Ihrem Vorhaben. Das erste Gespräch ist unverbindlich – gern auch persönlich in München.</p>
    <div class="close__mail" data-reveal><span class="t-label">E-Mail</span>{MAIL_LINK}</div>
    <div class="close__cta" data-reveal><a class="btn" href="~/contact/">Projekt anfragen <span class="arr" aria-hidden="true">→</span></a></div>
  </div>
</section>"""


def page(path, title, desc, body, current=None, intro=False, cls="", jsonld=""):
    depth = path.count("/")
    prefix = "../" * depth
    doc = f"""<!doctype html>
<html lang="de"{' data-intro' if intro else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="author" content="John-Henry Thyssen">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta name="theme-color" content="#efefef">
<link rel="home" href="~/">
<link rel="icon" href="~/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="~/assets/fonts/archivo-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="~/assets/css/site.css">
{HEAD_SCRIPT}
{jsonld}</head>
<body{(' class="' + cls + '"') if cls else ''}>
{header(current)}
<main id="inhalt">
{body}
</main>
{footer()}
<div class="pt" aria-hidden="true"><span class="pt__label"></span></div>
<script src="~/assets/js/lib/gsap.min.js" defer></script>
<script src="~/assets/js/lib/ScrollTrigger.min.js" defer></script>
<script src="~/assets/js/site.js" defer></script>
</body>
</html>
"""
    doc = doc.replace('href="~/"', f'href="{prefix or "./"}"').replace("~/", prefix)
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")


def chars(word):
    return "".join(f'<span class="ch">{E(c)}</span>' for c in word)


# ---------------------------------------------------------------- Startseite
def build_home():
    p, a = NEO, ACTI
    local = [
        ("01", "Vor Ort in München", "Ich arbeite in München und kenne die Region und ihre Unternehmen. Wenn Sie möchten, treffen wir uns persönlich – bei Ihnen oder in der Stadt."),
        ("02", "Ein direkter Ansprechpartner", "Keine Agentur mit wechselnden Zuständigen, kein Ticketsystem. Sie sprechen von Anfang bis Ende mit mir."),
        ("03", "Auch nach dem Launch da", "Ich begleite Ihr Projekt von der ersten Idee bis zur Veröffentlichung – und bin danach erreichbar, wenn Sie mich brauchen."),
    ]
    pr_local = "".join(f'<li data-reveal><span class="t-label">{n}</span><h3>{t}</h3><p>{d}</p></li>' for n, t, d in local)
    pr_promise = "".join(f'<li data-reveal><span class="t-label">{n}</span><h3>{t}</h3><p>{d}</p></li>' for n, t, d, _ in PROMISE)

    ref_items = "".join(f'<li><a href="~/work/{r["slug"]}/"><span>{r["no"]}</span>{E(r["name"])}</a></li>' for r in REFS)
    hero_index_block = f'  <div class="hero__index"><p class="t-label">Referenzen</p><ul>{ref_items}</ul></div>\n'

    work = f"""
    <article class="wk wk--stage" aria-labelledby="wk1">
      <a class="wk__media" href="~/work/{p['slug']}/" data-cursor="view" tabindex="-1" aria-hidden="true">
        <div class="stage" data-stage>{hero_img(p, 'Startseite von neomentric.com')}</div>
        <div class="wk__phone phone" data-speed="14">{img(p['img'] + '-mobile-600.jpg', 'neomentric.com auf dem Smartphone', 600, 1298)}</div>
      </a>
      <div class="wk__cap">
        <span class="wk__no">{p['no']}</span>
        <h3 class="wk__title" id="wk1"><a href="~/work/{p['slug']}/">{E(p['name'])}</a></h3>
        <p class="wk__meta">{E(p['short'])}<br><span class="tag">Abgeschlossenes Projekt</span></p>
        <p class="wk__links"><a class="lnk" href="~/work/{p['slug']}/">Case Study <span class="arr" aria-hidden="true">→</span></a><a class="lnk" href="{p['url']}" target="_blank" rel="noopener" data-cursor="open">neomentric.com <span class="arr arr--ne" aria-hidden="true">{NE}</span><span class="vh"> (öffnet in neuem Tab)</span></a></p>
      </div>
    </article>
    <article class="wk wk--scroll" aria-labelledby="wk2">
      <div class="wk__body">
        <a class="wk__media" href="~/work/{a['slug']}/" data-cursor="view" tabindex="-1" aria-hidden="true">
          <div class="win"><div class="win__bar"><span>{a['domain']}</span><span>Live</span></div>
          <div class="win__view">{img(a['img'] + '-full-1100.jpg', 'Startseite von actiself.com im Verlauf', 1100, a['full_h'], attrs=' data-scrollpage')}</div></div>
        </a>
        <figure class="wk__detail" data-speed="10"><div class="detail">{img(a['img'] + '-s1-1600.jpg', a['views']['s1'], 1600, 1000)}</div><figcaption class="t-label mute">{E(a['views']['s1'])}</figcaption></figure>
      </div>
      <div class="wk__cap">
        <span class="wk__no">{a['no']}</span>
        <h3 class="wk__title" id="wk2"><a href="~/work/{a['slug']}/">{E(a['name'])}</a></h3>
        <p class="wk__meta">{E(a['short'])}<br><span class="tag">Abgeschlossenes Projekt</span></p>
        <p class="wk__links"><a class="lnk" href="~/work/{a['slug']}/">Case Study <span class="arr" aria-hidden="true">→</span></a><a class="lnk" href="{a['url']}" target="_blank" rel="noopener" data-cursor="open">{a['domain']} <span class="arr arr--ne" aria-hidden="true">{NE}</span><span class="vh"> (öffnet in neuem Tab)</span></a></p>
      </div>
    </article>"""

    svc_rows = "".join(
        f"""<a class="svc__row" href="~/services/#{a}" data-reveal>
        <span class="svc__no">{n}</span><h3 class="svc__title">{t}</h3>
        <ol class="svc__list">{''.join(f'<li><span>0{i + 1}</span>{x}</li>' for i, x in enumerate(items))}</ol>
        <p class="svc__intro">{short}</p></a>""" for n, t, a, short, _, items in SERVICES)

    body = f"""
<div class="intro">
  <div class="intro__mono" aria-hidden="true"><span><b>J</b></span><span><b>H</b></span><span><b>T</b></span></div>
  <p class="intro__sub t-label" aria-hidden="true">Webdesign aus München</p>
  <button class="intro__skip" type="button">Intro überspringen</button>
</div>

<section class="hero" aria-labelledby="name">
  <div class="hero__meta t-label"><p>Independent Digital Designer</p><p>Webdesign aus München</p><p>Schnell. Sicher. Stylisch.</p></div>
  <h1 class="name" id="name" aria-label="John-Henry Thyssen – Webdesign aus München"><span class="vh">John-Henry Thyssen – Webdesign aus München</span><span class="nl nl-1" aria-hidden="true"><span class="ng">{chars('JOHN-')}</span><span class="ng">{chars('HENRY')}</span></span><span class="nl nl-2" aria-hidden="true">{chars('THYSSEN')}</span></h1>
  <figure class="hero__portrait portrait">{portrait()}</figure>
  <div class="hero__claim">
    <p class="claim" data-split><span>Ideen.</span> <span>Form.</span> <span>Digitale Erlebnisse.</span></p>
    <p class="hero__sub">Individuelle Websites für Unternehmen – persönlich betreut, direkt aus München.</p>
  </div>
{hero_index_block}</section>

<section class="sec wrap" aria-labelledby="stance-h">
  <div class="sec-head"><h2 class="sec-head__idx t-label" id="stance-h">(01) München</h2><p class="sec-head__aside t-label mute">Persönlich vor Ort</p></div>
  <div class="grid">
    <p class="stance__text" data-scrub-words>Ich entwickle individuelle Websites für Unternehmen – direkt aus München. Statt einer anonymen Agentur haben Sie einen festen Ansprechpartner, der die Region kennt und für ein Gespräch auch vorbeikommt.</p>
    <ul class="principles">{pr_local}</ul>
  </div>
</section>

<section class="sec wrap" style="padding-top:0" aria-labelledby="promise-h">
  <div class="sec-head"><p class="sec-head__idx t-label">(02) Versprechen</p><p class="sec-head__aside t-label mute">Was Sie bekommen</p>
    <h2 class="sec-head__title t-h2" id="promise-h" data-split>Schnell. Sicher. Stylisch.</h2></div>
  <div class="grid"><ul class="principles" style="margin-top:0">{pr_promise}</ul></div>
</section>

<section class="sec wrap" id="work" style="padding-top:0" aria-labelledby="work-h">
  <div class="sec-head"><p class="sec-head__idx t-label">(03) Referenzen</p><p class="sec-head__aside t-label mute num">02 Projekte, online</p>
    <h2 class="sec-head__title t-h2" id="work-h" data-split>Selected Work</h2></div>
  <div class="works">{work}</div>
</section>

<div class="chapter dark" data-chapter data-header="dark">
  <section class="sec wrap" aria-labelledby="about-h">
    <div class="sec-head"><p class="sec-head__idx t-label">(04) About</p><p class="sec-head__aside t-label mute">John-Henry Thyssen</p></div>
    <div class="about-s__grid">
      <h2 class="about-s__head" id="about-h" data-split>Ein Ansprechpartner in München – von der Idee bis zur fertigen Website.</h2>
      <div class="about-s__text" data-reveal>
        <p>Ich bin John-Henry Thyssen, Webdesigner aus München. Konzeption, Gestaltung und Entwicklung liegen bei mir in einer Hand – Sie sprechen von Anfang bis Ende mit derselben Person.</p>
        <p>Wir können uns persönlich treffen, Entscheidungen bleiben nachvollziehbar, und auch nach dem Launch bin ich bei Bedarf für Sie da.</p>
        <a class="lnk" href="~/about/">Mehr über mich <span class="arr" aria-hidden="true">→</span></a>
      </div>
    </div>
  </section>
  <section class="sec wrap" style="padding-top:0" aria-labelledby="svc-h">
    <div class="sec-head"><h2 class="sec-head__idx t-label" id="svc-h">(05) Leistungen</h2><p class="sec-head__aside t-label mute">Aus einer Hand</p></div>
    {svc_rows}
    <div class="svc__note"><p data-reveal>Auch nach dem Launch bin ich bei Bedarf erreichbar – für Anpassungen, Aktualisierungen oder Fragen. Feste Pakete gibt es nicht: Jedes Angebot entsteht nach einem ersten Gespräch und passt zu Ihrem Vorhaben.</p><div data-reveal><a class="lnk" href="~/services/">Mehr zu den Leistungen <span class="arr" aria-hidden="true">→</span></a></div></div>
  </section>
  <section class="sec wrap" style="padding-top:0" aria-labelledby="proc-h">
    <div class="sec-head"><p class="sec-head__idx t-label">(06)</p><p class="sec-head__aside t-label mute">Vier Schritte</p><h2 class="sec-head__title t-h2" id="proc-h" data-split>Arbeitsweise</h2></div>
    {steps_list(STEPS)}
  </section>
</div>

{close_section('(07) Kontakt')}
"""
    page("index.html", "John-Henry Thyssen – Webdesign aus München",
         "Webdesigner aus München: individuelle Websites für Unternehmen – schnell, sicher und stylisch. Persönlich betreut von der ersten Idee bis zur Veröffentlichung.",
         body, current="", intro=True, cls="home", jsonld=JSONLD)


# Markenversprechen: Titel, Kurztext (Startseite), Stichpunkte (Leistungen)
PROMISE = [
    ("01", "Schnell", "Ihre Website lädt zügig – auf dem Smartphone genauso wie am Schreibtisch. Dafür sorgen schlanker Code, optimierte Bilder und der Verzicht auf unnötige Technik.",
     ["Optimierte Ladezeiten", "Schlanker, sauberer Code", "Optimierte Bilder", "Gute Performance auf Smartphone und Desktop", "Keine unnötigen technischen Abhängigkeiten"]),
    ("02", "Sicher", "Je weniger Technik eine Website braucht, desto weniger lässt sich angreifen. Ich setze auf moderne Grundlagen und wenige Abhängigkeiten. Hundertprozentige Sicherheit gibt es nicht – unnötige Risiken lassen sich aber vermeiden.",
     ["Moderne technische Grundlagen", "Möglichst geringe Angriffsfläche", "Keine unnötigen Plugins", "Sicherheitsbewusste Entwicklung", "Saubere, wartbare Umsetzung"]),
    ("03", "Stylisch", "Kein Baukasten, keine austauschbare Vorlage. Ihre Website bekommt eine eigene Gestaltung, die zu Ihrem Unternehmen und Ihrer Branche passt.",
     ["Individuelles Webdesign", "Keine austauschbaren Templates", "Eigenständige visuelle Identität", "Hochwertige Typografie und Bildsprache", "Durchdachte Nutzerführung"]),
]

SERVICES = [
    ("01", "Web Design", "design", "Konzeption und Gestaltung individueller Websites.",
     "Konzeption und Gestaltung individueller Websites: von der Struktur über die Nutzerführung bis zu Typografie, Bildsprache und Farbwelt.",
     ["Individuelle Website-Konzeption", "Gestaltung und visuelle Ausarbeitung", "Typografie, Bildsprache und Farbwelt", "Nutzerführung und Seitenstruktur", "Passend zu Branche und Unternehmen"]),
    ("02", "Web Development", "development", "Technische Umsetzung bis zur Veröffentlichung.",
     "Technische Umsetzung des Entwurfs: schlank, responsiv und sorgfältig getestet – bis die Website online ist.",
     ["Technische Umsetzung", "Responsive Entwicklung für alle Geräte", "Funktionierende Interaktionen", "Optimierung und Qualitätssicherung", "Veröffentlichung der fertigen Website"]),
    ("03", "SEO", "seo", "Technische SEO-Grundlagen sind bei jeder Website dabei.",
     "Damit Ihre Website gefunden wird, gehören technische SEO-Grundlagen bei mir immer dazu. Bestimmte Google-Platzierungen kann niemand seriös garantieren – eine saubere Basis aber schon.",
     ["Suchmaschinenfreundliche Seitenstruktur", "Semantisches HTML und klare Überschriften", "Eigene Seitentitel und Meta Descriptions", "Optimierte Bilder, Ladezeiten und Mobilansicht", "Strukturierte Daten, wo sinnvoll"]),
]

JSONLD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"John-Henry Thyssen – Webdesign aus München","description":"Individuelle Websites für Unternehmen: Webdesign, Webentwicklung und technische SEO-Grundlagen.","email":"info@jht-webdesign.com","founder":{"@type":"Person","name":"John-Henry Thyssen","jobTitle":"Independent Digital Designer"},"address":{"@type":"PostalAddress","addressLocality":"München","addressCountry":"DE"},"areaServed":{"@type":"City","name":"München"},"knowsAbout":["Webdesign","Webentwicklung","Suchmaschinenoptimierung"]}</script>
"""


def steps_list(steps):
    items = "".join(f'<li data-reveal><span class="steps__no">{n}</span><h3>{t}</h3><p>{d}</p></li>' for n, t, d in steps)
    return f'<ol class="steps"><span class="steps__track" aria-hidden="true"><span class="steps__bar"></span></span>{items}</ol>'


STEPS = [
    ("01", "Erstgespräch", "Wir sprechen über Ihr Vorhaben, Ihre Ziele und den Rahmen. Unverbindlich."),
    ("02", "Konzept", "Struktur, Inhalte und Nutzerführung – bevor gestaltet wird."),
    ("03", "Design", "Typografie, Bildsprache, Farbwelt und Layouts für alle Bildschirmgrößen."),
    ("04", "Entwicklung & Launch", "Technische Umsetzung, Tests auf echten Geräten und Veröffentlichung."),
]


# ---------------------------------------------------------------- Work
def build_work():
    rows = "".join(f"""<a class="index__row" href="~/work/{p['slug']}/" data-cursor="view">
      <span class="index__no">{p['no']}</span><span class="index__name">{E(p['name'])}</span>
      <span class="index__sector">{E(p['sector'])}, {E(p['place'])}</span><span class="index__year num">{YEAR}</span></a>""" for p in PROJECTS)
    floats = "".join(img(p['img'] + '-hero-1000.jpg', '', 1000, 625) for p in PROJECTS)
    plates = "".join(f"""<article class="plate" aria-labelledby="pl-{p['slug']}">
      <a class="plate__media" href="~/work/{p['slug']}/" data-cursor="view" tabindex="-1" aria-hidden="true">
        {hero_img(p, 'Startseite des Konzepts für ' + p['name'], sizes='(max-width: 900px) 100vw, 66vw')}
        {img(p['img'] + '-s1-1600.jpg', '', 1600, 1000, cls='plate__alt')}
      </a>
      <div class="plate__info" data-reveal>
        <span class="plate__no">{p['no']}</span>
        <h2 class="plate__name" id="pl-{p['slug']}">{E(p['name'])}</h2>
        <p>{E(p['sector'])}, {E(p['place'])}</p>
        <p style="margin-top:12px">{E(p['teaser'])}</p>
        <span class="tag">Unabhängiges Redesign-Konzept</span>
        <p class="plate__links"><a class="lnk" href="~/work/{p['slug']}/">Case Study <span class="arr" aria-hidden="true">→</span></a><a class="lnk" href="~/projects/{p['slug']}/" target="_blank" rel="noopener" data-cursor="open">Website ansehen <span class="arr arr--ne" aria-hidden="true">{NE}</span><span class="vh"> (öffnet in neuem Tab)</span></a></p>
      </div>
    </article>""" for p in PROJECTS)
    body = f"""
<section class="ph-head" aria-labelledby="ph-h">
  <div class="ph-head__meta t-label"><span>Work</span><span class="num">03 Konzepte · {YEAR}</span></div>
  <h1 class="ph-head__title" id="ph-h" data-split>Work</h1>
  <div class="ph-head__lead"><p class="t-lead" data-reveal>Unabhängige Redesign-Konzepte für bestehende Unternehmen. Entstanden ohne Auftrag – umgesetzt als vollständige, funktionierende Websites, die Sie direkt im Browser ansehen können.</p></div>
</section>
<section class="wrap" aria-label="Projektindex">
  <nav class="index" aria-label="Projekte">{rows}</nav>
  <div class="float" aria-hidden="true">{floats}</div>
  <div class="plates">{plates}</div>
</section>
{close_section()}
"""
    page("work/index.html", "Work – John-Henry Thyssen",
         "Ausgewählte Arbeiten von John-Henry Thyssen: unabhängige Redesign-Konzepte für Finanz & Bau Concept, Pimperl Bad & Design und Uta Di Simone.",
         body, current="work/")


def build_case(i):
    p = PROJECTS[i]
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    k = p["img"]
    v = p["views"]
    ideas = "".join(f'<li data-reveal><span>{j + 1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for j, (t, d) in enumerate(p["ideas"]))
    body = f"""
<article>
<header class="cs-head">
  <div class="cs-head__meta t-label"><a href="~/work/">Work / {p['no']}</a><span class="tag">Unabhängiges Redesign-Konzept</span></div>
  <h1 class="cs-head__title" data-split>{E(p['name'])}</h1>
  <div class="cs-head__grid">
    <dl class="facts" data-reveal>
      <dt>Branche</dt><dd>{E(p['sector'])}</dd>
      <dt>Ort</dt><dd>{E(p['place'])}</dd>
      <dt>Umfang</dt><dd>{E(p['pages'])}</dd>
      <dt>Technik</dt><dd>{E(p['tech'])}</dd>
      <dt>Status</dt><dd>Unabhängiges Redesign-Konzept, {YEAR}</dd>
    </dl>
    <div class="cs-head__intro" data-reveal><p class="t-lead">{E(p['lead'])}</p><p>{E(p['intro'])}</p></div>
    <p class="cs-head__cta" data-reveal><a class="btn" href="~/projects/{p['slug']}/" target="_blank" rel="noopener" data-cursor="open">Website ansehen <span class="arr arr--ne" aria-hidden="true">{NE}</span><span class="vh"> (öffnet in neuem Tab)</span></a><a class="lnk" href="#ideen" data-no-pt>Gestaltungsideen <span class="arr" aria-hidden="true">↓</span></a></p>
  </div>
</header>
<div class="cs-hero"><div class="stage" data-stage>{hero_img(p, 'Startseite des Konzepts für ' + p['name'] + ', Desktop', lazy=False, sizes='100vw')}</div></div>
<aside class="note" aria-label="Hinweis"><div class="note__box" data-reveal><span class="t-label">Hinweis</span><p><strong>Unabhängiges Redesign-Konzept.</strong> Dieser Entwurf ist ohne Auftrag und ohne Zusammenarbeit mit {E(p['full'])} entstanden. Texte und Bilder stammen aus dem öffentlichen Webauftritt des Unternehmens und dienen hier ausschließlich der Präsentation des Konzepts.</p></div></aside>
<section class="ideas" id="ideen" aria-labelledby="ideas-h">
  <div class="sec-head"><p class="sec-head__idx t-label">Konzept</p><p class="sec-head__aside t-label mute num">{len(p['ideas']):02d} Ideen</p><h2 class="sec-head__title t-h2" id="ideas-h" data-split>Gestaltung</h2></div>
  <ol>{ideas}</ol>
</section>
<section class="views" aria-label="Ansichten">
  <div class="vrow vrow--a">
    <figure class="vfig" data-reveal><div class="detail">{img(k + '-s1-1600.jpg', v['s1'], 1600, 1000)}</div><figcaption><span>{E(v['s1'])}</span><span>Desktop</span></figcaption></figure>
    <figure class="vfig" data-speed="8"><div class="phone">{img(k + '-mobile-600.jpg', v['mobile'], 600, 1298)}</div><figcaption><span>{E(v['mobile'])}</span></figcaption></figure>
  </div>
  <div class="vrow vrow--b">
    <figure class="vfig"><div class="win"><div class="win__bar"><span>projects/{p['slug']}</span><span>Scrollverlauf</span></div><div class="win__view">{img(k + '-full-1100.jpg', v['full'], 1100, 5200, attrs=' data-scrollpage')}</div></div><figcaption><span>{E(v['full'])}</span><span>Bewegt sich mit dem Scrollen</span></figcaption></figure>
  </div>
  <div class="vrow vrow--c">
    <figure class="vfig" data-reveal><div class="detail">{img(k + '-s2-1600.jpg', v['s2'], 1600, 1000)}</div><figcaption><span>{E(v['s2'])}</span><span>Desktop</span></figcaption></figure>
    <figure class="vfig" data-speed="10"><div class="detail">{img(k + '-s3-1600.jpg', v['s3'], 1600, 1000)}</div><figcaption><span>{E(v['s3'])}</span><span>Desktop</span></figcaption></figure>
  </div>
</section>
<section class="cs-cta" aria-label="Website ansehen">
  <div class="cs-cta__in"><p class="t-small">Die vollständige Website läuft als Demo. Sie öffnet sich in einem neuen Tab und ist dort als Konzept gekennzeichnet.</p>
  <a class="big" href="~/projects/{p['slug']}/" target="_blank" rel="noopener" data-cursor="open">Website ansehen<span class="arr" aria-hidden="true">{NE}</span><span class="vh"> (öffnet in neuem Tab)</span></a></div>
</section>
</article>
<a class="next" href="~/work/{nxt['slug']}/" data-cursor="view" data-cursor-label="Next" data-header="dark">
  <span class="next__label t-label"><span>Nächstes Projekt</span><span>{nxt['no']} / 0{len(PROJECTS)}</span></span>
  <span class="next__name">{E(nxt['name'])}</span>
  <span class="next__img" aria-hidden="true">{img(nxt['img'] + '-hero-1000.jpg', '', 1000, 625)}</span>
</a>
"""
    page(f"work/{p['slug']}/index.html", f"{p['name']} – Case Study – John-Henry Thyssen",
         f"{p['name']}: unabhängiges Redesign-Konzept von John-Henry Thyssen. {p['teaser']}",
         body, current="work/")


def build_ref(p, nxt):
    k = p["img"]
    v = p["views"]
    ext = ' target="_blank" rel="noopener" data-cursor="open"'
    vh = '<span class="vh"> (öffnet in neuem Tab)</span>'
    ideas = "".join(f'<li data-reveal><span>{j + 1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for j, (t, d) in enumerate(p["ideas"]))
    body = f"""
<article>
<header class="cs-head">
  <div class="cs-head__meta t-label"><span>Work / {p['no']}</span><span class="tag">Abgeschlossenes Projekt</span></div>
  <h1 class="cs-head__title" data-split>{E(p['name'])}</h1>
  <div class="cs-head__grid">
    <dl class="facts" data-reveal>
      <dt>Kunde</dt><dd>{E(p['client'])}</dd>
      <dt>Branche</dt><dd>{E(p['sector'])}</dd>
      <dt>Umfang</dt><dd>{E(p['pages'])}</dd>
      <dt>Technik</dt><dd>{E(p['tech'])}</dd>
      <dt>Status</dt><dd>Abgeschlossen, online seit {YEAR}</dd>
      <dt>Website</dt><dd><a class="mail" href="{p['url']}"{ext}>{p['domain']}</a></dd>
    </dl>
    <div class="cs-head__intro" data-reveal><p class="t-lead">{E(p['lead'])}</p><p>{E(p['intro'])}</p></div>
    <p class="cs-head__cta" data-reveal><a class="btn" href="{p['url']}"{ext}>Website ansehen <span class="arr arr--ne" aria-hidden="true">{NE}</span>{vh}</a><a class="lnk" href="#umsetzung" data-no-pt>Umsetzung <span class="arr" aria-hidden="true">↓</span></a></p>
  </div>
</header>
<div class="cs-hero"><div class="stage" data-stage>{hero_img(p, 'Startseite von ' + p['domain'] + ', Desktop', lazy=False, sizes='100vw')}</div></div>
<section class="ideas" id="umsetzung" aria-labelledby="ideas-h">
  <div class="sec-head"><p class="sec-head__idx t-label">Design und Technik</p><p class="sec-head__aside t-label mute num">{len(p['ideas']):02d} Punkte</p><h2 class="sec-head__title t-h2" id="ideas-h" data-split>Umsetzung</h2></div>
  <ol>{ideas}</ol>
</section>
<section class="views" aria-label="Screenshots der Website">
  <div class="vrow vrow--a">
    <figure class="vfig" data-reveal><div class="detail">{img(k + '-s1-1600.jpg', v['s1'], 1600, 1000)}</div><figcaption><span>{E(v['s1'])}</span><span>Desktop</span></figcaption></figure>
    <figure class="vfig" data-speed="8"><div class="phone">{img(k + '-mobile-600.jpg', v['mobile'], 600, 1298)}</div><figcaption><span>{E(v['mobile'])}</span></figcaption></figure>
  </div>
  <div class="vrow vrow--b">
    <figure class="vfig"><div class="win"><div class="win__bar"><span>{p['domain']}</span><span>Live</span></div><div class="win__view">{img(k + '-full-1100.jpg', v['full'], 1100, p['full_h'], attrs=' data-scrollpage')}</div></div><figcaption><span>{E(v['full'])}</span><span>Bewegt sich mit dem Scrollen</span></figcaption></figure>
  </div>
  <div class="vrow vrow--c">
    <figure class="vfig" data-reveal><div class="detail">{img(k + '-s2-1600.jpg', v['s2'], 1600, 1000)}</div><figcaption><span>{E(v['s2'])}</span><span>Desktop</span></figcaption></figure>
    <figure class="vfig" data-speed="10"><div class="detail">{img(k + '-s3-1600.jpg', v['s3'], 1600, 1000)}</div><figcaption><span>{E(v['s3'])}</span><span>Desktop</span></figcaption></figure>
  </div>
</section>
<section class="cs-cta" aria-label="Website ansehen">
  <div class="cs-cta__in"><p class="t-small">Die Website ist online. Sie öffnet sich in einem neuen Tab. Alle Screenshots auf dieser Seite zeigen die veröffentlichte Website unverändert.</p>
  <a class="big" href="{p['url']}"{ext}>{p['domain']}<span class="arr" aria-hidden="true">{NE}</span>{vh}</a></div>
</section>
</article>
<a class="next" href="~/work/{nxt['slug']}/" data-cursor="view" data-cursor-label="Next" data-header="dark">
  <span class="next__label t-label"><span>Nächstes Projekt</span><span>{nxt['no']} / {len(REFS):02d}</span></span>
  <span class="next__name">{E(nxt['name'])}</span>
  <span class="next__img" aria-hidden="true">{img(nxt['img'] + '-hero-1000.jpg', '', 1000, 625)}</span>
</a>
{close_section()}
"""
    page(f"work/{p['slug']}/index.html", p["title"], p["desc"], body, current=NAV[1][0])


# ---------------------------------------------------------------- About
def build_about():
    items = [
        ("Was ich mache", "Individuelle Websites für Unternehmen – Konzeption, Gestaltung, Entwicklung und technische SEO-Grundlagen."),
        ("Wo ich arbeite", "In München. Ich kenne die Region und ihre Unternehmen, und wir können uns jederzeit persönlich treffen."),
        ("Worauf ich achte", "Schnell, sicher, stylisch: schlanker Code, wenige Abhängigkeiten und eine Gestaltung, die zu Ihnen passt."),
        ("Wie ich arbeite", "Direkt und in überschaubaren Schritten. Sie sprechen immer mit der Person, die Ihre Website gestaltet und baut – auch nach dem Launch."),
    ]
    li = "".join(f'<li data-reveal><h3>{t}</h3><p>{d}</p></li>' for t, d in items)
    body = f"""
<section class="ph-head" aria-labelledby="ph-h">
  <div class="ph-head__meta t-label"><span>About</span><span>John-Henry Thyssen · München</span></div>
  <h1 class="ph-head__title" id="ph-h" data-split>About</h1>
</section>
<section class="about" aria-label="Über John-Henry Thyssen">
  <figure class="about__portrait portrait" data-clip>{portrait('Porträt · Platzhalter')}</figure>
  <div class="about__text" data-reveal>
    <p class="t-lead">Ich bin John-Henry Thyssen, Webdesigner aus München. Ich konzipiere, gestalte und entwickle Websites für Unternehmen – von der ersten Idee bis zur Veröffentlichung.</p>
    <p>Gestaltung und Technik gehören für mich zusammen. Weil ich beides selbst umsetze, geht zwischen Entwurf und fertiger Website nichts verloren: Typografie, Abstände und Bewegungen funktionieren im Browser so, wie sie gedacht sind.</p>
    <p>Für jedes Projekt suche ich eine eigene Form statt einer Vorlage. Eine Website soll klar zeigen, wer dahintersteht, schnell laden und sich auf jedem Bildschirm gut bedienen lassen.</p>
  </div>
  <ul class="about__list">{li}</ul>
</section>
{close_section()}
"""
    page("about/index.html", "About – John-Henry Thyssen, Webdesigner aus München",
         "John-Henry Thyssen, Webdesigner aus München: Konzeption, Gestaltung und Entwicklung individueller Websites für Unternehmen – persönlich und aus einer Hand.",
         body, current="about/")


# ---------------------------------------------------------------- Services
def build_services():
    rows = "".join(
        f"""<div class="svc__row" id="{a}" data-reveal>
        <span class="svc__no">{n}</span><h2 class="svc__title">{t}</h2>
        <ol class="svc__list">{''.join(f'<li><span>0{i + 1}</span>{x}</li>' for i, x in enumerate(items))}</ol>
        <p class="svc__intro">{intro}</p></div>""" for n, t, a, _, intro, items in SERVICES)
    promise = "".join(f'<li data-reveal><span class="t-label">{n}</span><h3>{t}</h3><p>{d}</p><ol class="svc__list" style="margin-top:18px">{"".join(f"<li><span>0{i + 1}</span>{x}</li>" for i, x in enumerate(items))}</ol></li>' for n, t, d, items in PROMISE)
    body = f"""
<section class="ph-head" aria-labelledby="ph-h">
  <div class="ph-head__meta t-label"><span>Services</span><span>Web Design · Web Development · SEO</span></div>
  <h1 class="ph-head__title" id="ph-h" data-split>Services</h1>
  <div class="ph-head__lead"><p class="t-lead" data-reveal>Websites aus einer Hand, direkt aus München – von der ersten Idee über Konzept und Gestaltung bis zur technischen Umsetzung, Veröffentlichung und Betreuung danach.</p></div>
</section>
<section class="svc-page" aria-label="Leistungen">{rows}</section>
<section class="sec wrap" aria-labelledby="promise-h">
  <div class="sec-head"><p class="sec-head__idx t-label">Versprechen</p><p class="sec-head__aside t-label mute">Was das konkret heißt</p><h2 class="sec-head__title t-h2" id="promise-h" data-split>Schnell. Sicher. Stylisch.</h2></div>
  <div class="grid"><ul class="principles" style="margin-top:0">{promise}</ul></div>
</section>
<section class="sec wrap" style="padding-top:0" aria-labelledby="proc-h">
  <div class="sec-head"><p class="sec-head__idx t-label">Ablauf</p><p class="sec-head__aside t-label mute">Vier Schritte</p><h2 class="sec-head__title t-h2" id="proc-h" data-split>Arbeitsweise</h2></div>
  {steps_list(STEPS)}
</section>
<section class="price" style="padding-top:0" aria-labelledby="price-h">
  <h2 id="price-h" data-reveal>Individuelle Anfragen statt Pakete</h2>
  <div style="grid-column:6/12" class="price__text" data-reveal>
    <p>Ich arbeite ohne feste Pakete und ohne Pauschalpreise. Nach einem ersten Gespräch erhalten Sie ein Angebot, das zu Ihrem Vorhaben und Ihrem Umfang passt.</p>
    <p>Nach dem Launch bin ich weiter für Sie erreichbar – bei Anpassungen, Aktualisierungen oder Fragen. Und weil ich in München sitze, besprechen wir das gern auch persönlich.</p>
  </div>
</section>
{close_section()}
"""
    body = body.replace('<div style="grid-column:6/12" class="price__text" data-reveal>', '<div class="price__text" data-reveal>')
    page("services/index.html", "Leistungen: Webdesign, Webentwicklung und SEO in München – John-Henry Thyssen",
         "Webdesign, Webentwicklung und technische SEO-Grundlagen aus einer Hand in München: individuelle Websites, schnell, sicher und stylisch. Individuelle Anfragen statt Pakete.",
         body, current="services/")


# ---------------------------------------------------------------- Contact
def build_contact():
    body = f"""
<section class="ph-head" aria-labelledby="ph-h">
  <div class="ph-head__meta t-label"><span>Contact</span><span>Erstgespräch in München</span></div>
  <h1 class="ph-head__title" id="ph-h" data-split>Contact</h1>
  <div class="ph-head__lead"><p class="t-lead" data-reveal>Erzählen Sie mir von Ihrem Vorhaben. Das erste Gespräch ist unverbindlich – per Video oder gern persönlich in München.</p></div>
</section>
<section class="contact" aria-label="Kontakt">
  <div class="contact__aside" data-reveal>
    <dl>
      <div><dt class="t-label">E-Mail</dt><dd>{MAIL_LINK}</dd></div>
      <div><dt class="t-label">WhatsApp</dt><dd><a class="btn btn--line" href="https://wa.me/4915120271857" target="_blank" rel="noopener" data-cursor="open">WhatsApp <span class="arr arr--ne" aria-hidden="true">{NE}</span><span class="vh"> (öffnet in neuem Tab)</span></a></dd></div>
      <div><dt class="t-label">Standort</dt><dd>München – persönliche Treffen möglich</dd></div>
      <div><dt class="t-label">Erstgespräch</dt><dd>Unverbindlich</dd></div>
      <div><dt class="t-label">Leistungen</dt><dd>Web Design · Web Development · SEO</dd></div>
    </dl>
  </div>
  <form class="form" id="anfrage" novalidate data-reveal>
    <div class="form__grid">
      <div class="field" data-required="Bitte Ihren Namen angeben."><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required><span class="err" aria-live="polite"></span></div>
      <div class="field" data-required="Bitte Ihre E-Mail-Adresse angeben."><label for="f-mail">E-Mail</label><input id="f-mail" name="email" type="email" autocomplete="email" required><span class="err" aria-live="polite"></span></div>
      <div class="field field--full" data-required="Bitte schreiben Sie eine Nachricht."><label for="f-msg">Nachricht</label><textarea id="f-msg" name="nachricht" rows="5" required></textarea><span class="err" aria-live="polite"></span></div>
    </div>
    <div class="form__foot"><p>Beim Senden öffnet sich Ihr E-Mail-Programm mit einer vorausgefüllten Nachricht. Es wird nichts über einen Server übertragen. Mehr in der <a class="lnk" href="~/datenschutz/" style="font-size:inherit;letter-spacing:0;text-transform:none;font-weight:500;padding:0">Datenschutzerklärung</a>.</p><button class="btn" type="submit">Nachricht senden <span class="arr" aria-hidden="true">→</span></button></div>
    <p class="form__status" id="form-status" role="status" tabindex="-1" hidden></p>
  </form>
</section>
<div style="height:var(--sec)"></div>
"""
    page("contact/index.html", "Kontakt – John-Henry Thyssen, Webdesign aus München",
         "Kontakt zu John-Henry Thyssen, Webdesigner aus München: unverbindliches Erstgespräch zu Ihrem Website-Projekt – per Video oder persönlich.",
         body, current="contact/")


# ---------------------------------------------------------------- Rechtliches
def build_legal():
    lm = '<a class="mail" href="mailto:host@jht-webdesign.com">host@jht-webdesign.com</a>'
    ext = ' target="_blank" rel="noopener"'
    imp = f"""
<section class="ph-head" aria-labelledby="ph-h">
  <div class="ph-head__meta t-label"><span>Rechtliches</span><span>Stand: November {YEAR}</span></div>
  <h1 class="ph-head__title ph-head__title--long" id="ph-h">Impressum</h1>
</section>
<section class="prose"><div class="prose__in">
  <h2>Angaben gemäß § 5 DDG</h2>
  <p>John-Henry Thyssen<br>Webdesign und Entwicklung individueller Unternehmenswebsites<br>Metzstraße 14<br>81667 München<br>Deutschland</p>
  <h2>Kontakt</h2>
  <p>E-Mail: {lm}<br>WhatsApp/Telefon: <a class="mail" href="tel:+4915120271857">+49 151 20271857</a></p>
  <h2>Umsatzsteuer</h2>
  <p><span class="ph">Angabe nach Klärung mit dem Finanzamt</span></p>
  <h2>Haftung für Links</h2>
  <p>Diese Website enthält Links zu externen Websites, etwa zu Referenzprojekten. Für deren Inhalte sind ausschließlich die jeweiligen Betreiber verantwortlich. Zum Zeitpunkt der Verlinkung waren keine Rechtsverstöße erkennbar; bei Bekanntwerden entferne ich entsprechende Links umgehend.</p>
</div></section>"""
    page("impressum/index.html", "Impressum – John-Henry Thyssen, Webdesign aus München",
         "Impressum der Website von John-Henry Thyssen, Webdesign und Entwicklung individueller Unternehmenswebsites in München.", imp)

    ds = f"""
<section class="ph-head" aria-labelledby="ph-h">
  <div class="ph-head__meta t-label"><span>Rechtliches</span><span>Stand: November {YEAR}</span></div>
  <h1 class="ph-head__title ph-head__title--long" id="ph-h">Datenschutz</h1>
</section>
<section class="prose"><div class="prose__in">
  <h2>1. Verantwortlicher</h2>
  <p>John-Henry Thyssen<br>Metzstraße 14<br>81667 München<br>Deutschland<br>E-Mail: {lm}</p>

  <h2>2. Überblick</h2>
  <p>Diese Website ist eine statische Website ohne Benutzerkonten, ohne Newsletter und ohne Analyse- oder Tracking-Dienste. Sie setzt keine Cookies. Schriften und Skripte werden vom selben Server geladen wie die Website, es werden keine Inhalte von Drittanbietern eingebunden.</p>
  <p>Personenbezogene Daten fallen trotzdem an: technisch bedingt beim Aufruf der Website durch den Hosting-Anbieter und, wenn Sie mich kontaktieren, bei der Kommunikation per E-Mail oder WhatsApp. Das wird im Folgenden erklärt.</p>

  <h2>3. Hosting über GitHub Pages</h2>
  <p>Die Website wird über GitHub Pages bereitgestellt, einen Dienst der GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA.</p>
  <p>Beim Aufruf der Website verarbeitet GitHub technisch notwendige Zugriffsdaten, insbesondere Ihre IP-Adresse, Datum und Uhrzeit des Abrufs, die aufgerufene Adresse, die zuvor besuchte Seite (Referrer) sowie Angaben zu Browser und Betriebssystem. Nach eigenen Angaben speichert GitHub die IP-Adressen der Besucher von GitHub-Pages-Websites zu Sicherheitszwecken. Mir werden diese Daten nicht zur Auswertung bereitgestellt.</p>
  <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Mein berechtigtes Interesse liegt in der sicheren, stabilen und schnellen Bereitstellung der Website. Dabei können Daten in die USA übermittelt werden. GitHub ist nach dem EU-US Data Privacy Framework zertifiziert, für das ein Angemessenheitsbeschluss der EU-Kommission besteht (Art. 45 DSGVO).</p>
  <p>Weitere Informationen: <a class="mail" href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement"{ext}>Datenschutzerklärung von GitHub</a>.</p>

  <h2>4. Domain</h2>
  <p>Die Domain jht-webdesign.com wird bei der IONOS SE, Elgendorfer Straße 57, 56410 Montabaur, Deutschland, verwaltet. Die Inhalte der Website liegen nicht bei IONOS, sondern werden über GitHub Pages ausgeliefert.</p>

  <h2>5. Verschlüsselung</h2>
  <p>Die Website wird über eine verschlüsselte Verbindung (HTTPS) ausgeliefert. Sie erkennen das an „https://“ in der Adresszeile Ihres Browsers.</p>

  <h2>6. Speicherung im Browser</h2>
  <p>Für den Übergang zwischen zwei Seiten legt die Website beim Klick auf einen internen Link einen kurzen technischen Vermerk („jht-pt“) im Sitzungsspeicher (sessionStorage) Ihres Browsers ab. Er enthält keine personenbezogenen Daten, wird nicht an mich oder Dritte übertragen und beim Laden der nächsten Seite bzw. spätestens beim Schließen des Tabs gelöscht. Rechtsgrundlage ist § 25 Abs. 2 Nr. 2 TDDDG.</p>

  <h2>7. Kontakt per E-Mail</h2>
  <p>Wenn Sie mir eine E-Mail schreiben, verarbeite ich Ihre E-Mail-Adresse, Ihren Namen und den Inhalt Ihrer Nachricht, um Ihre Anfrage zu beantworten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, wenn Ihre Anfrage auf einen Vertrag zielt, sonst Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an der Beantwortung von Anfragen).</p>
  <p>Ihre Angaben lösche ich, sobald sie für die Bearbeitung nicht mehr erforderlich sind, sofern keine gesetzlichen Aufbewahrungspflichten entgegenstehen. E-Mail-Anbieter: <span class="ph">Anbieter des Postfachs ergänzen</span></p>

  <h2>8. Kontakt per WhatsApp</h2>
  <p>Sie können mich auch über WhatsApp erreichen. WhatsApp ist ein Dienst der WhatsApp Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Irland, die zum Meta-Konzern gehört. Wenn Sie mich über WhatsApp kontaktieren, verarbeitet WhatsApp unter anderem Ihre Telefonnummer, Ihren Profilnamen und Metadaten der Kommunikation (zum Beispiel Zeitpunkt der Nachrichten). Die Inhalte der Nachrichten sind nach Angaben von WhatsApp Ende-zu-Ende-verschlüsselt. Daten können dabei auch an Meta in die USA übermittelt werden; Meta ist nach dem EU-US Data Privacy Framework zertifiziert.</p>
  <p>Ich nutze die Nachrichten ausschließlich, um Ihre Anfrage zu beantworten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO bzw. Art. 6 Abs. 1 lit. f DSGVO. Die Nutzung ist freiwillig – wenn Sie WhatsApp nicht verwenden möchten, schreiben Sie mir bitte per E-Mail.</p>
  <p>Weitere Informationen: <a class="mail" href="https://www.whatsapp.com/legal/privacy-policy-eea"{ext}>Datenschutzrichtlinie von WhatsApp</a>.</p>

  <h2>9. Formular auf der Kontaktseite</h2>
  <p>Das Formular auf der Kontaktseite sendet keine Daten an einen Server. Beim Absenden öffnet sich Ihr E-Mail-Programm mit einer vorausgefüllten Nachricht; erst wenn Sie diese E-Mail selbst abschicken, erhalte ich Ihre Angaben (siehe Abschnitt 7).</p>

  <h2>10. Externe Links</h2>
  <p>Diese Website verlinkt auf andere Websites, etwa auf Referenzprojekte. Erst wenn Sie einen solchen Link anklicken, wird die fremde Website aufgerufen; für die Datenverarbeitung dort ist der jeweilige Betreiber verantwortlich.</p>

  <h2>11. Ihre Rechte</h2>
  <p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch gegen Verarbeitungen auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO (Art. 21). Wenden Sie sich dafür einfach an die oben genannte E-Mail-Adresse.</p>
  <p>Außerdem können Sie sich bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO), zum Beispiel beim Bayerischen Landesamt für Datenschutzaufsicht, Promenade 18, 91522 Ansbach.</p>
</div></section>"""
    page("datenschutz/index.html", "Datenschutz – John-Henry Thyssen, Webdesign aus München",
         "Datenschutzerklärung der Website von John-Henry Thyssen: Hosting über GitHub Pages, keine Cookies und kein Tracking, Kontakt per E-Mail oder WhatsApp.", ds)

    nf = """
<section class="nf" aria-labelledby="ph-h">
  <div class="ph-head__meta t-label"><span>Fehler 404</span><span>Seite nicht gefunden</span></div>
  <h1 class="ph-head__title" id="ph-h">404</h1>
  <p class="t-lead" style="margin-top:32px;max-width:30ch">Diese Seite gibt es nicht – oder nicht mehr.</p>
  <p style="margin-top:32px"><a class="btn" href="~/">Zur Startseite <span class="arr" aria-hidden="true">→</span></a></p>
</section>"""
    page("404.html", "Seite nicht gefunden – John-Henry Thyssen", "Diese Seite wurde nicht gefunden.", nf)


# ---------------------------------------------------------------- Demos
BADGE = """<!-- jht-concept -->
<style>
#jht-concept{position:fixed;left:12px;bottom:12px;z-index:2147483000;display:flex;align-items:stretch;max-width:calc(100vw - 24px);font:500 12px/1.35 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;letter-spacing:.01em;color:#efefef;background:#0b0b0b;box-shadow:0 12px 32px -12px rgba(0,0,0,.55);text-align:left}
#jht-concept *{box-sizing:border-box}
#jht-concept a,#jht-concept button{color:inherit;font:inherit;background:none;border:0;margin:0;cursor:pointer;text-decoration:none;border-radius:0}
#jht-concept .jc-t{padding:9px 12px;min-width:0}
#jht-concept .jc-t b{display:block;font-weight:700;letter-spacing:.09em;text-transform:uppercase;font-size:10.5px;color:#fff}
#jht-concept .jc-t span{display:block;color:#a6a6a6}
#jht-concept .jc-l,#jht-concept .jc-x{display:flex;align-items:center;padding:0 12px;border-left:1px solid #2b2b2b;white-space:nowrap}
#jht-concept .jc-l:hover,#jht-concept .jc-x:hover{background:#1f1f1f}
#jht-concept .jc-x{font-size:15px}
#jht-concept.is-min .jc-t span,#jht-concept.is-min .jc-l{display:none}
#jht-concept :focus-visible{outline:2px solid #fff;outline-offset:-4px}
__MOBILE__
</style>
<div id="jht-concept" role="note" aria-label="Hinweis: Unabhängiges Redesign-Konzept">
  <div class="jc-t"><b>Unabhängiges Redesign-Konzept</b><span>von John-Henry Thyssen – kein Auftrag von __NAME__</span></div>
  <a class="jc-l" href="__CASE__">Zur Case Study</a>
  <button class="jc-x" type="button" aria-expanded="true" aria-label="Hinweis verkleinern">–</button>
</div>
<script>(function(){var b=document.getElementById('jht-concept');if(!b)return;var x=b.querySelector('.jc-x'),s=b.querySelector('.jc-t span'),t0=s.textContent;function set(m,keep){b.classList.toggle('is-min',m);x.textContent=m?'+':'–';x.setAttribute('aria-expanded',String(!m));x.setAttribute('aria-label',m?'Hinweis aufklappen':'Hinweis verkleinern');if(keep){try{m?sessionStorage.setItem('jht-concept-min','1'):sessionStorage.setItem('jht-concept-min','0')}catch(e){}}}var st=null;try{st=sessionStorage.getItem('jht-concept-min')}catch(e){}if(st==='1')set(true);else if(st!=='0')setTimeout(function(){if(!b.matches(':hover')&&!b.contains(document.activeElement))set(true)},5000);x.addEventListener('click',function(){set(!b.classList.contains('is-min'),true)});window.addEventListener('submit',function(e){e.preventDefault();e.stopImmediatePropagation();set(false,true);s.textContent='Demo: Formulare sind hier deaktiviert – es wird nichts gesendet.';setTimeout(function(){s.textContent=t0},6000)},true)})();</script>
<!-- /jht-concept -->
"""


def build_demos():
    mobile = {"pimperl": "@media (max-width:1023px){#jht-concept{bottom:76px}}"}
    for p in PROJECTS:
        folder = ROOT / "projects" / p["slug"]
        if not folder.is_dir():
            print("FEHLT:", folder)
            continue
        badge = (BADGE.replace("__NAME__", E(p["full"])).replace("__CASE__", f"../../work/{p['slug']}/")
                 .replace("__MOBILE__", mobile.get(p["slug"], "")))
        for f in sorted(folder.glob("*.html")):
            s = f.read_text(encoding="utf-8")
            s = re.sub(r"<!-- jht-concept -->.*?<!-- /jht-concept -->\n?", "", s, flags=re.S)
            if 'name="robots"' not in s:
                s = s.replace("<head>", '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
            i = s.lower().rfind("</body>")
            if i == -1:
                print("kein </body>:", f)
                continue
            s = s[:i] + badge + s[i:]
            f.write_text(s, encoding="utf-8")


def build_misc():
    (ROOT / "robots.txt").write_text("User-agent: *\nDisallow: /projects/\n", encoding="utf-8")
    (ROOT / "assets/img/favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0b0b0b"/>'
        '<text x="32" y="41" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="22" text-anchor="middle" letter-spacing="-.5" fill="#efefef">JHT</text></svg>',
        encoding="utf-8")


if __name__ == "__main__":
    build_home()
    for i, r in enumerate(REFS):
        build_ref(r, REFS[(i + 1) % len(REFS)])
    if SHOW_WORK:
        build_work()
        for i in range(len(PROJECTS)):
            build_case(i)
    build_about()
    build_services()
    build_contact()
    build_legal()
    if SHOW_WORK:
        build_demos()
    build_misc()
    print("fertig")
