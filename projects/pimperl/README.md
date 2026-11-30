# Website-Entwurf W. Pimperl Bad & Design e.K., München-Schwabing

Statische Website (HTML, CSS, JavaScript ohne Bibliotheken) plus `kontakt.php` für das Kontaktformular.
**Nicht veröffentlicht.** Alle Seiten tragen `<meta name="robots" content="noindex, nofollow">`, `robots.txt` sperrt alles. Beides vor dem Livegang entfernen.

## Starten

- ZIP entpacken und `index.html` im Browser öffnen, oder
- im Ordner `python3 -m http.server 8000` starten und `http://localhost:8000` aufrufen.
- Für den echten Formularversand auf einen Webspace mit PHP (7.4 oder neuer) und eingerichtetem `mail()` hochladen.

## Seiten (22)

| Datei | Inhalt |
|---|---|
| `index.html` | Bühne mit drei Bildern, Logo, Auszeichnungen, Fakten, Leistungsverzeichnis (alle 7 Bereiche gleichrangig), Bad, Projektband, Heizung, Elektro, Sanitär, Ausstellung, Generationen, Kundenstimmen, FAQ, Kontakt |
| `leistungen.html` | Ihre Vorteile (6), alle Leistungsbereiche mit Bild und Schwerpunkten |
| `badezimmer.html` | Badplanung und -sanierung, Gewerke, fugenlose Bäder, barrierefrei (GGT, Ratgeber-PDF), Ablauf in 6 Schritten, Fachleute |
| `sanitaer-trinkwasser.html`, `heizung-regenerative-energien.html`, `gasanlagen.html`, `elektrotechnik.html`, `fliesenarbeiten.html`, `weitere-leistungen.html` | Leistungen als Datenblatt, Kleinarbeiten, Projektbilder, zuständige Mitarbeiter, Blättern zwischen den Bereichen |
| `galerie.html` | 17 eigene Bilder als Mosaik mit Filter (Bäder, Heizung & Rohbau, Ausstellung) und Bildansicht |
| `unternehmen.html` | Geschichte seit 1996, Zeitleiste, Auszeichnungen, Checker Tobi, 25 Jahre Ralf Schwab, Erinnerung an Werner Pimperl |
| `team.html` | Lucas Pimperl mit Werdegang, Büro, Meister und Montage, Auszubildende, Sprachen, Teamleben |
| `partner-marken.html` | 15 Herstellerlogos (Bad/Sanitär, Heiztechnik), 4 Partnerbetriebe, Partner-Ausstellungen (PDF) |
| `kundenstimmen.html` | 11 Kundenstimmen von der alten Website |
| `faq.html` | 21 Fragen in 5 Themen, mit FAQPage-Daten für Suchmaschinen |
| `jobs.html` | Anlagenmechaniker SHK, Praktikum, Leistungen, Aufgaben, „vormittags vorbeikommen“ |
| `downloads.html` | 4 PDFs von der alten Website (lokal in `assets/docs/`) |
| `kontakt.html` | Kontaktdaten, Formular mit den Feldern des alten Formulars, Anfahrt |
| `impressum.html`, `datenschutz.html`, `danke.html`, `404.html` | Pflicht- und Systemseiten |

Erzeugt mit `python3 -I _werkzeuge/build.py`, geprüft mit `python3 -I _werkzeuge/pruefen.py`. Bildgrößen erzeugt `_werkzeuge/bilder.py` (braucht die Originale in `_alt/`, nicht im ZIP).

## Gestaltung

**Farben aus dem Logo:** Limette `#a8c50f` und Blau `#19528f` (aus der Logodatei gemessen), dazu ein Nachtblau aus dem Logoblau für dunkle Flächen und warme Kalksteintöne aus den Fliesen der eigenen Projekte.
**Schrift:** Jost (geometrisch, Futura-Linie wie bei Raumwerkstätten) für Überschriften und Bedienelemente, EB Garamond (wie bei West One und Hugo Oliver) für Fließtext. Beide selbst gehostet.
**Logo:** aus der Originaldatei freigestellt, je eine Fassung für hellen (`logo-color.png`) und dunklen Grund (`logo-light.png`).
**Bilder:** ausschließlich Fotos von pimperl.de, keine Stockfotos und keine generierten Bilder.

### Zuordnung der Referenzen

| Referenz | Übernommene Komposition | Wo |
|---|---|---|
| raumwerkstaetten.de | Vollbildfoto mit dunklem Schleier und großer, leichter Überschrift in der Mitte | Bühne Start, Kopf Bad, Galerie, Jobs |
| | Feste Kontaktleiste rechts (Telefon, E-Mail, Anfrage) | alle Seiten ab 1024 px, darunter Aktionsleiste unten |
| | Dunkles Projektband mit Pfeilen | Start „Projekte“ |
| | Wechselnde Bild-Text-Zeilen, FAQ-Feld in Blaugrau, große blaue Kontaktüberschrift | Start, Unternehmen, alle Seiten unten |
| derrieger.de | Heller Markenbalken **unter** dem Vollbild, beim Scrollen oben fest | Start |
| | Auszeichnungen als schwarze Blöcke rechts im Bild | Start (Meisterpreis 2016, Inno Werker Award 2026, Komfort & Barrierefrei), groß auf Unternehmen |
| | Großes Bild mit überlappender Texttafel | Start „Bäder“, Bad „Barrierefrei“ |
| | Markenreihe der Lieferanten | Partner & Marken |
| westonebathrooms.com | Eingerücktes, gerahmtes Bild mit Text unten links, Punkte als Slider-Steuerung | Kopf aller technischen Leistungsseiten, Leistungen, Unternehmen; Punkte in der Bühne und bei den Kundenstimmen |
| | Text-Bild-Paar mit viel Luft, schwarze Knöpfe | Start „Ausstellung“, Elektro, Unternehmen |
| hugooliver.com | Startseite: Logo, Überschrift, ruhige Zeile, zwei Handlungsoptionen auf abgedunkeltem Foto; Leiste mit Kennzahlen darunter; Kopfzeile mit Telefon | Start, Kopfzeile aller Unterseiten |
| | Portfolio: Mosaik aus hohen und kurzen Kacheln, Titel in Versalien im Bild, „Bild ansehen“ unterstrichen | Galerie |

Die Auftraggeber-Screenshots der Referenzen lagen nicht vor; verglichen wurde mit eigenen Aufnahmen der vier Websites (28.11.2026).

## Kontaktformular

Das alte Jimdo-Formular lässt sich nicht übernehmen (läuft nur bei Jimdo). Ersatz:
- `kontakt.php` prüft die Felder, verwirft Spam (verstecktes Feld, Mindest-Verweildauer) und sendet die Anfrage per `mail()` an `info@pimperl.de`, mit Antwortadresse des Absenders. Ohne JavaScript leitet es auf `danke.html` weiter.
- Mit JavaScript wird per `fetch` gesendet, Fehler stehen unter dem jeweiligen Feld. Ist kein PHP verfügbar (lokal, reiner Webspace), öffnet ein Link das E-Mail-Programm mit allen Angaben.
- Felder wie im Original: Anrede, Name, Angebots-/Rechnungsanschrift, Adresse Bauvorhaben, Telefon, E-Mail, Eigentümer/Mieter/Verwalter, Nachricht, Datenschutzhinweis. Pflichtfelder wie im Original.
- **Vor dem Livegang:** `ABSENDER` in `kontakt.php` auf eine Adresse der eigenen Domain setzen und einen Testversand machen.

## Noch zu bestätigen (vor Livegang mit Lucas Pimperl klären)

1. **Firmenname:** Impressum nennt „Werner Pimperl Bad & Design e.K.“, Logo und Website „W. Pimperl Bad & Design e.K.“. Beides übernommen; bitte offizielle Schreibweise bestätigen.
2. **Werner Pimperl:** Die alte Teamseite berichtet vom Abschied 2025. Der Entwurf zeigt ihn als Gründer mit einem kurzen Erinnerungstext (Unternehmen, Team). Bitte Wortlaut von der Familie freigeben lassen.
3. **Bildtitel in der Galerie** beschreiben nur, was zu sehen ist (z. B. „Dusche mit Glasabtrennung“). Orte, Kunden und Projektdaten fehlen und wurden nicht ergänzt. Die alte Website nennt die Bäder „barrierefrei“. Das wurde nicht übernommen, weil es auf den Fotos nicht erkennbar ist.
4. **Auszeichnungsblock „Komfort & Barrierefrei, GGT-zertifiziert seit 2018“:** Laut Teamseite sind Lucas Pimperl und Andreas Gamel seit 2018 zertifiziert. Bitte bestätigen, dass dies als Betriebsauszeichnung gezeigt werden darf.
5. **Fußbodenheizung** steht als eigener Punkt auf der Heizungsseite (belegt durch Galerie, Jobseite und FAQ, aber nicht in der alten Heizungsliste).
6. **Marken- und Partnerlogos** stammen von der alten Website; das Logo mit dem Vierpass wird Elements (Dachau) zugeordnet. Die Einteilung in „Bad und Sanitär“ und „Heiztechnik“ ist neu.
7. **Kundenstimmen:** Quelle (z. B. Google) unbekannt; der doppelte Eintrag „Fam. Schib.“ ist entfallen, offensichtliche Tippfehler sind korrigiert.
8. **Öffnungszeiten:** Die alte Website nennt nur „telefonisch vormittags am besten erreichbar“. Feste Zeiten bitte nachreichen.
9. **Datenschutz:** sachlich für eine Seite ohne Cookies, Tracking und eingebundene Fremddienste geschrieben (Google Maps, Analytics, KI-Chat und Jimdo-Abschnitte entfallen). Hosting-Anbieter ist als Platzhalter markiert. Keine Rechtsberatung, bitte prüfen lassen.
10. **Impressum:** Inhalt von der alten Website übernommen; der Absatz „Bildnachweise“ nennt zusätzlich die Logos Dritter. Bitte rechtlich prüfen.
11. **Bildrechte:** Projekt- und Teamfotos (Fotostudio Melissa Bungarz) von pimperl.de; Freigabe für die neue Website nötig.
12. **Weiterleitungen:** Die alten Adressen (`/leistungsspektrum/badezimmer/` usw.) brauchen 301-Weiterleitungen auf die neuen Dateien.
13. **Bildqualität:** Die Projektfotos sind Handyaufnahmen. Für Vollbildflächen auf dem Niveau der Referenzen empfiehlt sich ein Fotoshooting von drei bis vier fertigen Bädern; die Layouts sind darauf vorbereitet (Bilddatei tauschen, `bilder.py` und `build.py` laufen lassen).

## Prüfung (29.11.2026)

- `pruefen.py`: 22 Seiten, alle internen Links, Anker, Bilder und `srcset`-Quellen vorhanden; genau eine `h1` je Seite, keine Sprünge in der Überschriftenfolge, jedes Bild mit `alt`, jedes Feld mit `label`, `title`, `description` und `lang` überall gesetzt.
- Externe Links (KiKA, GGT-Akademie, Instagram) antworten mit HTTP 200.
- Sichtprüfung im Browser bei 1440, 1024, 820, 768 und 390 px: kein seitliches Scrollen, keine Konsolenfehler, keine fehlenden Bilder oder Schriften.
- Getestet: Mega-Menü (Klick, Maus, Escape), Vollbildmenü mobil (Fokus, Escape, Tab-Schleife), Bühnen-Slider mit Pause, Galerie-Filter (Statusmeldung, per `#bad` verlinkbar), Bildansicht (Pfeiltasten, Escape, Fokus zurück), Formular (8 Fehlermeldungen unter den Feldern, Fokus auf erstes Fehlerfeld, Ausweichweg über das E-Mail-Programm ohne PHP).
- `prefers-reduced-motion`: keine Bewegung, kein automatischer Bildwechsel. Ohne JavaScript sind alle Inhalte sichtbar.
- `kontakt.php` konnte lokal nicht ausgeführt werden (kein PHP installiert); der Versand ist auf dem Zielserver zu testen.

## Lizenzen

| Bestandteil | Lizenz |
|---|---|
| Jost, EB Garamond (Google Fonts, selbst gehostet) | SIL Open Font License 1.1 |
| Fotos, Logo, PDFs | W. Pimperl Bad & Design e.K., Freigabe nötig |
| Hersteller- und Partnerlogos | jeweilige Rechteinhaber |
