# Rettungsplan für FreeGEOS

> **Version 1.1.3** (30. Dezember 2026): GitHub-Kommentare der Planer-Engine mit 1.1.2 zusammengeführt (nur Kommentare, kein Code); Info-Fenster mit der Zeile „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“. Von Johannes bestätigt („super, alles geht“) und hochgeladen.

[English](README.en.md)

Flucht- und Rettungspläne nach DIN ISO 23601 / ASR A1.3 zeichnen – unter
FreeGEOS (PC/GEOS). Rettungsplan enthält die Werkzeuge, Menüs und Leisten von
GeoDraw und dazu das Menü und die Leiste **Plan**.

![Beispielplan](bilder/plan.png)

[Programmfenster](bilder/programm.png) · [Zeichen wählen](bilder/auswahl.png) ·
[Schwebender Werkzeugkasten](bilder/werkzeugkasten.png) ·
[Alle 32 ISO-Zeichen](bilder/zeichen.png) · [Beispielplan als PDF](fertig/Beispielplan.pdf)

> **Wichtig:** Das Programm hilft beim Zeichnen und prüft formale Vorgaben. Ob
> Fluchtwege, Zeichen und Notrufnummern stimmen, muss vor dem Aushang eine
> fachkundige Person vor Ort prüfen.

## Installation

`RETTPL.GEO` aus dem Ordner `fertig` in den Ordner `WORLD` der
FreeGEOS-Installation kopieren, `RETTPLAN.000` (den *Beispielplan*) in den
Ordner `DOCUMENT`. `RETTPLEC.GEO` ist die Fehlerprüf-Version für das EC-System.

Die englische Ausgabe *Escape Plan* ist `ESCPL.GEO` (EC: `ESCPLEC.GEO`) mit dem
Beispiel `EXAMPLE_.000`. Beide Ausgaben können nebeneinander installiert sein und
öffnen gegenseitig ihre Pläne. Texte, die schon auf dem Plan stehen, behalten ihre
Sprache; *Plan einrichten* und *Legende aktualisieren* schreiben sie neu.

## In sieben Schritten zum Plan

1. **Plan einrichten**: Blatt (A3, für Einzelräume A4), Titel und Planangaben.
2. **Raum**, **Wand**, **Tür**, **Fenster**: Grundriss zeichnen. Außenwände
   ab 17,5 cm, Innenwände dünner.
3. **Fluchtfläche**: in Flur oder Treppenraum klicken, er wird grün.
4. **Fluchtweg**: in Fluchtrichtung ziehen; Pfeile kommen von selbst.
5. **Zeichen wählen**: Notausgang, Erste Hilfe, Feuerlöscher … setzen, dann den
   blauen **Standort**.
6. *Plan → Legende aktualisieren*: Die Legende zeigt genau das, was auf dem
   Plan vorkommt.
7. *Plan → Plan prüfen*, danach drucken.

## Menü und Leiste Plan

| Befehl | Wirkung |
|---|---|
| Plan einrichten | Titelzeile, Verhalten im Brandfall und bei Unfällen, Legende, Übersichtsplan, Planangaben |
| Wand, Raum, Tür, Fenster, Maß | wie in GeoGrundriss; auch *Raum* und *Wand nach Maß* |
| Raumname | Name aus der Liste, auf Wunsch mit Fläche |
| Fluchtfläche | geschlossenen Raum hellgrün (Flur) oder grün (Treppenraum) anlegen |
| Fluchtweg | grünes Band mit Richtungspfeilen, Breite wählbar |
| Zeichen und Bauteile | 32 Zeichen nach ISO 7010, Richtungspfeile, Treppen, Aufzug, Einrichtung |
| Standort | blauer Punkt; es gibt immer nur einen |
| Legende aktualisieren | Legende neu aufbauen |
| Plan prüfen | Bericht mit OK / FEHLT / Hinweis |
| Plan drehen | in 90-Grad-Schritten lagerichtig drehen; Zeichen und Texte bleiben aufrecht |
| Plan zentrieren / ohne Rahmen markieren | Zeichnung ausrichten oder als Ganzes bearbeiten |
| Maßstab | 1:20 bis 1:350, rechnet auf Wunsch um |

## Werkzeuggruppen

Die Werkzeuge der Leiste Plan bestehen aus sechs kleinen Gruppen. Mit
*Optionen → Werkzeugleisten einrichten* lässt sich jede in eine andere Leiste
oder in den schwebenden Werkzeugkasten legen; einzelne Werkzeuge lassen sich
ausblenden. Zwischen den Gruppen bricht jede Leiste um.
*Optionen → Einstellungen sichern* merkt sich die Anordnung.

| Gruppe | Inhalt |
|---|---|
| Wände, Türen, Fenster | Wand, Raum, Tür, Fenster |
| Fluchtweg und Zeichen | Fluchtfläche, Fluchtweg, Zeichen, Standort |
| Raumname und Maß | Raumname, Maß |
| Zeichen, Einrichten | Zeichenauswahl und *Plan einrichten* öffnen |
| Wand- und Türmaße | Auswahl: Wanddicke, Türart und -breite, Fensterbreite |
| Raum- und Wegwahl | Auswahl: Raumname, Flur/Treppenraum, Fluchtwegbreite |

Die Statuszeile zeigt die eingestellte Vorgabe in eckigen Klammern.

## Umgesetzte Vorgaben

| Vorgabe (DIN ISO 23601) | im Programm |
|---|---|
| Blatt mindestens A3, Einzelraum A4 | Auswahl beim Einrichten, Prüfung |
| Maßstab mindestens 1:250, Einzelraum 1:350 | Prüfung |
| Titelzeile 7 % der kürzeren Seite, Buchstaben 60 % davon | automatisch |
| Schrift mindestens 2 mm, Zeichen mindestens 7 mm | Vorgabe, Zeichen werden geprüft |
| Außenwände 1,6 mm, Innenwände 0,6 mm | beim Zeichnen automatisch, Prüfung |
| Übersichtsplan höchstens 10 % der Fläche | Feldgröße |
| Fluchtweg hellgrün, Pfeile sicherheitsgrün, Standort blau | feste Farben |

Grundlage sind die öffentlich zugängliche Vorschau der ISO 23601:2020 und
Veröffentlichungen zu DIN ISO 23601:2021-11 und ASR A1.3, nicht der vollständige
Normtext.

**Gut zu wissen**

- Nach dem Umrechnen auf einen kleineren Maßstab können Wände zu dünn sein; die
  Prüfung meldet das. Besser gleich im endgültigen Maßstab zeichnen.
- Nach dem Drehen die Richtung der Notausgangszeichen (links/rechts) prüfen.
- Drehen, Zentrieren, Einrichten und Umrechnen lassen sich nicht mit
  *Rückgängig* zurücknehmen; viermal drehen ergibt die alte Lage.
- Im Feld Übersichtsplan bleiben GeoDraw-Formen und das Zeichen Sammelstelle
  beim Drehen und Umrechnen stehen.
- Mit schrägen Wänden ist die Raumfläche eine Näherung.
- Zum Drucken in A3 im Druckdialog unter *Optionen* das Papier „A3“ wählen.
- Die Regeltexte sind Textobjekte und lassen sich mit dem Text-Werkzeug ändern.

## Was aus GeoDraw dabei ist

Zeiger, Drehen, Zoom, Text, Linie, Rechteck, abgerundetes Rechteck, Ellipse,
Bogen, Linienzug, Kurve, Bitmap-Werkzeuge; Farben, Raster, Verläufe,
Linienstärke und Pfeile; Spiegeln, Drehen, Neigen, Größe; Gruppieren,
Ausrichten, Reihenfolge; Duplizieren, Einfügen in Formen, Form erzeugen;
Schriften und Absätze; Lineale, Gitter, Hilfslinien; Grafik importieren und
exportieren; Blattgröße, Drucken. Alle diese Befehle wirken auch auf Wände,
Fluchtwege und Zeichen. Keine Benutzerebenen, kein Vorlagen-Assistent.

## Änderungen

- **1.1.1** Sprechende Namen im Quelltext (Küchenplaner-Glossar der
  Planer-Engine übertragen, dazu eigene Kurzcluster; siehe
  `ARCHITEKTUR.md`), Verhalten unverändert.

- **1.1** Werkzeuge der Leiste Plan als sechs Gruppen für „Werkzeugleisten
  einrichten“ und den schwebenden Werkzeugkasten; Symbole statt Textfelder für
  Zeichen, Einrichten, Wand, Tür, Fenster, Raum, Fläche und Fluchtweg; aktuelle
  Vorgabe in der Statuszeile. Eine in 1.0 gesicherte Leistenanordnung beginnt
  einmal wieder mit der Voreinstellung.
- **1.0** erste Fassung

## Technik

- `rettpl.goc` Klassen und Oberfläche, `gdraw.goh` GeoDraw-Teil, `gplan.goh`
  Menü und Dialoge Plan, `gbar.goh` Werkzeuggruppen, `gframe.goh` Rahmen, Legende, Prüfung, `gtool.goh`
  Mauswerkzeuge, `gsym.goh` Zeichen und Bauteile, `gzeich.goh` Polygone der
  Zeichen, `garea.goh` Räume und ganzer Plan, `gobj.goh` Zeichenobjekte,
  `gdoc.goh` Dokument und Druck, `gcmd.goh` Befehle, `gmath.goh` Umrechnung.
- `tools/make_zeichen.py` erzeugt die Zeichen, `tools/make_icon.py` die Symbole,
  `tools/make_englisch.py` die englische Ausgabe,
  `tools/pruefe_tasten.py` prüft die unterstrichenen Buchstaben der Menüs.
- Kennung RETP, Dokumente RETD, Hersteller-ID 16506.
- Ausgangspunkt ist GeoGrundriss 1.0. Die Zeichen stammen aus
  `@iso-safety-signs/assets` (MIT), siehe `zeichen/QUELLE.md`.

## Bauen

Mit dem FreeGEOS-SDK (bluewaysw/pcgeos, CI-latest) und Open Watcom 2:

```
cp -r Rettungsplan $LOCAL_ROOT/Appl/Rettungsplan
cd $LOCAL_ROOT/Appl/Rettungsplan
mkmf && pmake depend
pmake rettpl.geo rettplec.geo
```

Die englische Ausgabe entsteht aus demselben Quelltext. Ihre Texte stehen in
`englisch/texte.txt`; fehlt dort einer oder wurde der deutsche geändert, bricht das
Skript mit einer Meldung ab:

```
python3 tools/make_englisch.py
cp -r EscapePlan $LOCAL_ROOT/Appl/EscapePlan
cd $LOCAL_ROOT/Appl/EscapePlan
mkmf && pmake depend
pmake escpl.geo escplec.geo
```

---

2026 © Johannes Möller, Syhra · Apache-2.0

## Echte GeoWrite-Hilfe (25. Dezember 2026)

Aus `hilfe/rettungsplan-de.txt` und `hilfe/rettungsplan-en.txt` wurde die compilierte Hilfedatei `fertig/RETTH.000` („Rettungsplan Hilfe“), `fertig/ESCPH.000` („Escape Plan Help“) erzeugt (mit `tools/hilfe.py`; Inhaltsverzeichnis mit blauen Pfeilen). Sie gehört nach `USERDATA\HELP`; F1 bzw. das Fragezeichen öffnet sie. Nur eine Sprachfassung mit demselben Langnamen darf dort liegen. Von Johannes auf seinem System bestätigt und hochgeladen.
