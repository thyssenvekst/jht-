# John-Henry Thyssen – Website

Statische, mehrseitige Website (HTML, CSS, JavaScript). Kein Framework, kein Backend, keine externen Dienste.
Schrift (Archivo, variabel) und GSAP 3.12.5 mit ScrollTrigger liegen lokal unter `assets/`.

## Starten

```
cd jht-website
python3 -m http.server 8000
```
Dann `http://localhost:8000` öffnen. (Seiten verlinken Ordner wie `work/`, deshalb über einen Server statt per Doppelklick öffnen.)

## Seiten

| Pfad | Inhalt |
|---|---|
| `/` | Intro (beim ersten Aufruf und beim Neuladen der Startseite, nicht bei Navigation innerhalb der Website; überspringbar per Klick, Taste, Scrollen oder Wischen), Hero mit Name und Porträt-Platzhalter, Haltung, Selected Work, About, Leistungen, Arbeitsweise, Kontakt |
| `/work/` | Projektindex mit Bildvorschau am Cursor, Projekttafeln |
| `/work/fbc/`, `/work/pimperl/`, `/work/uta-di-simone/` | Case Studies (gleiches Grundlayout) |
| `/about/`, `/services/`, `/contact/` | Über mich, Leistungen mit Ablauf, Kontakt mit Formular (Platzhalter) |
| `/impressum/`, `/datenschutz/`, `/404.html` | Platzhalter bzw. Fehlerseite |
| `/projects/fbc/`, `/projects/pimperl/`, `/projects/uta-di-simone/` | Vollständige Demos der Redesign-Konzepte |

## Bearbeiten

- Alle Seiten entstehen aus `_werkzeuge/build.py` (Texte, Projektdaten, Struktur). Nach Änderungen: `python3 -I _werkzeuge/build.py`.
- Gestaltung: `assets/css/site.css`. Verhalten: `assets/js/site.js`.
- Projektansichten: `assets/img/work/` (Bildschirmaufnahmen der Demos, 1440 px Desktop / 390 px Smartphone, doppelte Auflösung).

## Projekt-Demos

Kopien der `dist`-Fassungen aus `Akquise/entwuerfe/` (FBC, Pimperl) bzw. der Einzelseite (Uta Di Simone). Die Originale wurden nicht verändert.
In den Kopien ergänzt `build.py` auf jeder Seite:
- einen Hinweis „Unabhängiges Redesign-Konzept – kein Auftrag von …“ mit Link zur Case Study (klappt nach 5 Sekunden ein, bleibt sichtbar),
- eine Formularsperre: Absenden zeigt „Demo: Formulare sind hier deaktiviert“, es wird nichts gesendet,
- `noindex` (falls nicht vorhanden). `robots.txt` sperrt `/projects/`.
`kontakt.php` von Pimperl wurde bewusst nicht kopiert.

## Offene Platzhalter

1. **Porträt** – Platzhalter in Hero und About (`portrait()` in `build.py`). Foto im Hochformat 4:5 als `<img>` einsetzen.
2. **Kontaktformular** – nicht angebunden; zeigt beim Absenden ehrlich „Nicht gesendet“. Für echten Versand einen Formular-Dienst oder ein Skript beim Hoster anbinden.
3. **Impressum und Datenschutz** – nur Gliederung mit Platzhaltern, keine rechtlichen Angaben.

## Vor der Veröffentlichung

1. Domain (Wunsch: jht.de) klären; danach `canonical`, `og:url`, `og:image` und eine `sitemap.xml` mit absoluten Adressen ergänzen.
2. **Rechte an Texten und Bildern der drei Unternehmen** prüfen: Case Studies und Demos zeigen Inhalte aus deren öffentlichen Websites. Die Konzepte sind klar als unabhängig gekennzeichnet, ersetzen aber keine Freigabe.
3. **Uta Di Simone:** Die Demo lädt ihre Fotos weiterhin von `image.jimcdn.com` (wie der Originalentwurf). Für eine Veröffentlichung ohne Fremdserver die Bilder lokal ablegen und in der Datenschutzerklärung berücksichtigen.
4. Hosting mit HTTPS; 404-Seite beim Hoster auf `/404.html` setzen. Beim Hochladen `_werkzeuge/` und diese `README.md` weglassen.
5. Impressum, Datenschutz und Formularversand ergänzen.

## Prüfung (29.11.2026)

- Chrome (Playwright) bei 1920, 1440, 1280, 1024, 768 (Hochformat) und 390 px: kein horizontales Scrollen, Name passt bei allen Breiten exakt ins Raster.
- 382 interne Links, Bilder und `srcset`-Quellen per Skript geprüft: keine Fehler. 38 Demo-Seiten mit Hinweis und `noindex`.
- Keine Fehler in der Konsole. Intro, Seitenübergänge, Cursor (View/Open), Mobilmenü, Formularprüfung und Demo-Formularsperre getestet.
- `prefers-reduced-motion`: kein Intro, keine Bewegung, alle Inhalte sichtbar, Cursor ohne Verzögerung.
- Ohne JavaScript sind alle Inhalte sichtbar.
