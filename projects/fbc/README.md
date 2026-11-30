# Website-Entwurf Finanz & Bau Concept Immobilien – Inh. Alfred Kunz, Olching

Statische Website (HTML, CSS, JavaScript ohne Bibliotheken). Läuft auf jedem Webspace und lokal: ZIP entpacken und `index.html` öffnen oder im Ordner `python3 -m http.server` starten.
**Nicht veröffentlicht.** Alle Seiten tragen `<meta name="robots" content="noindex, nofollow">`; vor einem Livegang entfernen.

## Seiten

| Datei | Inhalt |
|---|---|
| `index.html` | Start: Vollbild-Foto, drei hervorgehobene Angebote, Zitat Alfred Kunz, zwei Geschäftsbereiche, Team, Region, Kontakt |
| `immobilienangebote.html` | Alle 17 aktuellen Angebote als Objektregister mit Filter (Grundstücke, Häuser, Wohnungen) |
| `neubauimmobilien.html` | Neubau über Bauträger, ehrlicher Hinweis „derzeit kein Neubau inseriert“, Referenzen |
| `gebrauchtimmobilien.html` | 10 Bestandsobjekte, Ankaufsuche für Eigentümer |
| `grundstuecke.html` | 7 Grundstücke, Grundstücksverkauf mit Architekten/Bauunternehmen |
| `bautraeger-vertrieb.html` | Auswahlprinzip der Bauträger, 7 aktuelle und ehemalige Bauträgerpartner, Referenzen |
| `maklertaetigkeit.html` | Leistungen, Makleralleinauftrag mit/ohne, Immobilienreferenzen |
| `verkauf-und-vermittlung.html` | Ablauf in 6 Schritten, Exposé-Unterlagen, Netzwerk |
| `region.html` | Landkreise Fürstenfeldbruck, Dachau, Starnberg, München mit Angebotszahlen |
| `ueber-uns.html`, `team.html` | Büro, fünf Leistungen, Alfred Kunz, Gisela Hergesell-Kunz, Christine Art, Eva Loewe |
| `kontakt.html` | Anschrift, Telefon, Fax, E-Mail, Sprechzeiten, Instagram, OpenStreetMap-Link, Formular |
| `impressum.html`, `datenschutz.html`, `404.html` | Pflichtseiten, Fehlerseite |

Erzeugt mit `python3 -I _werkzeuge/build.py` (nicht im ZIP; liegt im Projektordner). Gestaltung: `assets/css/site.css`, Verhalten: `assets/js/site.js`.

## Gestaltung (Fassung 2, fotografiegeführt)

- **Fotografie im Mittelpunkt:** Startseite und alle Unterseiten beginnen mit einem Vollbild-Foto echter Objekte aus den Referenzen bzw. Angeboten von Finanz & Bau Concept; Titel, Brotkrumen und Einleitungszeile stehen im Bild. Navigation darüber transparent und weiß, beim Scrollen hell.
- **Startseite als Abfolge unterschiedlicher Kompositionen:** Vollbild mit Schnellzugriff-Leiste (01–04) → ein Angebot sehr groß mit überlappendem Infofeld, zwei weitere versetzt → Foto/Farbfeld-Paar mit dem Zitat von Alfred Kunz → zwei Geschäftsbereiche als randlose Bildflächen → Teamfoto mit Namen → Region → Kontaktband über Vollbild-Foto.
- **Typografie:** Newsreader aufrecht in normaler Strichstärke für Überschriften (keine Kursiv-Akzente), Schibsted Grotesk für Text und gesperrte Versal-Labels. Knöpfe eckig und versal.
- **Farben aus dem Firmenzeichen:** Signalrot (#e0392a, als Schrift #b92f1f), Schiefergrau (Farbfeld #42535b), warmer Kalksteinton.
- **Großformate:** Für die Vollbildflächen wurden fünf Referenzfotos aus den Originaldateien der alten Website in 1920 px neu exportiert (`ref-*-1920.jpg`).
- **Kein Tracking, keine Cookies, keine externen Schriften oder Skripte.**
- Orientierung an sarainnyc.com, bosleyrealestate.com, greenwoodking.com, mrealestate.com (Bildführung, überlappende Infofelder, Foto/Farbfeld-Paare, reduzierte Versal-Navigation); luxurypresence.com angesehen. Keine Inhalte oder Grafiken übernommen.

## Quellen (abgerufen 28.11.2026)

- **fbcimmobilien.de** (Start, Über uns, Angebot, Maklertätigkeit, Kontakt, Impressum; gesichert in `_alt/`): alle Texte, Teamnamen, Rollen und E-Mail-Adressen, Sprechzeiten, Bauträgerpartner, alle Fotos und Logos.
- **ImmoScout24-Anbieterliste** `portal.immobilienscout24.de/ergebnisliste/95358265` und die 17 Exposés: Titel, Ort, Preis, Fläche, Zimmer, Baujahr, erster Absatz der Objektbeschreibung, Titelbild. Links führen auf genau diese Exposés.

## Offene Punkte (vor Livegang mit Herrn Kunz klären)

1. **Angebote sind ein Stand vom 28.11.2026.** Die Seite zeigt sie statisch. Für den Betrieb: entweder die Liste regelmäßig neu erzeugen (Skript vorhanden) oder ein Objekt-Widget/eine Schnittstelle des Portals einbinden.
2. **Neubau:** Aktuell ist kein Neubauobjekt inseriert; die Seite sagt das offen. Laufende Bauträgerprojekte nachtragen.
3. **Team:** Auf dem Gruppenfoto sind sieben Personen, auf der alten Website werden vier genannt. Für Eva Loewe gibt es kein Foto (dort ein Platzhalterbild), hier Initialen. Namen und Rollen der übrigen Personen bei Bedarf ergänzen.
4. **Impressum:** Die Verlinkung der EU-OS-Plattform wurde weggelassen (Plattform seit 20.07.2025 eingestellt). Der Absatz zu Google Analytics gehört nicht ins Impressum und entfällt, weil diese Seite nichts davon nutzt. Der alte Absatz zum Hamburger Link-Urteil von 1998 ist durch einen kurzen Links-Hinweis ersetzt. Bitte rechtlich prüfen lassen.
5. **Datenschutz:** sachlich für eine Seite ohne Cookies und Fremddienste geschrieben, keine Rechtsberatung. Hosting-Anbieter fehlt noch (markiert).
6. **Kontaktformular:** öffnet das E-Mail-Programm mit fertiger Nachricht (`mailto:`), es gibt keinen Server-Versand. Für echten Versand ein Formular-Backend beim Hoster anbinden.
7. **Foto der Hauptstraße:** wird auf der alten Kontaktseite verwendet; ob es das Bürogebäude zeigt, ist nicht belegt, daher neutral beschriftet.
8. **Rechte:** Fotos und Logos stammen von fbcimmobilien.de, Objektbilder aus den eigenen ImmoScout24-Inseraten; Logos der Bauträgerpartner von der alten Website. Freigabe durch den Inhaber nötig.
9. Fax-Nummer 08142 6528180 ist nur als Text angegeben (nicht klickbar).

## Prüfung (28.11.2026)

- 15 Seiten: alle internen Links, Bilder und `srcset`-Quellen per Skript geprüft, keine Fehler; genau eine `h1` je Seite; jedes Bild mit `alt`, `width`, `height`.
- Alle 17 Exposé-Links antworten mit HTTP 200.
- Sichtprüfung bei 1440, 1130, 1030, 820 und 375 px: kein horizontales Scrollen; Menü ab 1120 px als Vollbildmenü (öffnen, schließen, Escape).
- Objektfilter: Häuser zeigt 2 von 17, Statusmeldung für Screenreader, Filter per `#haus` direkt verlinkbar.
- Kontaktformular: Pflichtfelder mit Fehlermeldung unter dem Feld, Fokus auf das erste Fehlerfeld, Anliegen per `?anliegen=` vorbelegt.
- `prefers-reduced-motion`: keine Bewegung. Ohne JavaScript sind alle Inhalte sichtbar.

## Lizenzen

| Bestandteil | Lizenz |
|---|---|
| Schibsted Grotesk, Newsreader (über Fontsource) | SIL OFL 1.1, `assets/fonts/LICENSE-*` |
| Fotos, Logos, Objektbilder | Finanz & Bau Concept Immobilien, Freigabe nötig |
