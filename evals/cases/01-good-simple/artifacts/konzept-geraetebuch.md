# Gerätebuch – Konzept

Version 1.2 · 18.11.2026 · Interne IT
Abgestimmt mit: Gerätewart, Leitung Vermessung, Leitung Bauphysik

## 1. Ausgangslage

Wir verleihen intern 64 Messgeräte und Zubehörteile an die Projektteams: Tachymeter, zwei Laserscanner, Wärmebildkameras, Feuchte- und Schallpegelmessgeräte sowie Baustellen-Laptops. 18 davon sind kalibrierpflichtig. Heute läuft die Ausleihe über die Datei `Geraeteliste.xlsx` auf dem Fileserver und das Whiteboard im Gerätelager.

Die Auswertung für 2025 (Details in `auswertung-ist-zustand.md`):

- 1.140 Ausleihen, im Schnitt 4–5 pro Arbeitstag, Spitzen bis 14 am Montagvormittag
- 23 dokumentierte Konflikte (Gerät doppelt verplant oder nicht auffindbar)
- 4 überschrittene Kalibrierfristen, davon eine mit Wiederholungsmessung beim Kunden (ca. 3.200 €)

## 2. Ziele und Erfolgskriterien

| Ziel | Messgröße | Zielwert (6 Monate nach Einführung) |
|---|---|---|
| Weniger Konflikte | Doppelbuchungen und nicht auffindbare Geräte | < 5 pro Halbjahr |
| Kalibrierung im Griff | Einsätze mit abgelaufener Kalibrierung | 0 |
| Geräte schneller finden | „Wo ist Gerät X?" ohne Rückfrage beantwortbar | > 90 % der Fälle |
| Weniger Pflegeaufwand | Zeit des Gerätewarts für Listenpflege (heute ca. 3 h/Woche) | −50 % |

## 3. Bewusst nicht enthalten

- Keine Kostenverrechnung auf Projekte – das bleibt in der Zeiterfassung.
- Keine Wartungsplanung außer Kalibrierung.
- Keine native App. Die Weboberfläche ist fürs Smartphone optimiert.
- Keine ERP-Anbindung. Projektnummern kommen aus dem nächtlichen CSV-Export, den der Zeiterfassungs-Export schon heute erzeugt.

## 4. Funktionsumfang (MVP)

1. **Geräteliste** mit Status (verfügbar, reserviert, ausgegeben, in Kalibrierung, defekt), aktuellem Standort bzw. Projekt und Historie.
2. **Reservierung** für einen Zeitraum mit Projektnummer. Überschneidungen werden abgelehnt; das System schlägt den nächsten freien Zeitraum oder ein gleichwertiges Gerät vor.
3. **Ausgabe und Rückgabe per QR-Code.** Jedes Gerät bekommt einen Aufkleber mit der URL `/g/<Inventarnummer>`. Handykamera → Geräteseite → „Mitnehmen" bzw. „Zurückgeben". Bei der Rückgabe optional „Defekt melden" mit Foto.
4. **Kalibrierung.** Pro Gerät ein Feld „nächste Kalibrierung fällig am". Ein täglicher Job um 07:00 schickt dem Gerätewart und seiner Vertretung eine Sammelmail mit allen Geräten, die in den nächsten 14 Tagen fällig werden. Reservierungen, deren Ende nach dem Fälligkeitsdatum liegt, lassen sich nicht anlegen; bereits bestehende betroffene Reservierungen stehen mit in der Sammelmail.
5. **Wochenübersicht als PDF**, jeden Freitag automatisch im Lager-Ordner auf dem Fileserver. Sie dient gleichzeitig als Rückfallebene (siehe Abschnitt 6).

## 5. Rollen und Rechte

- **Alle Mitarbeitenden:** Geräte ansehen, reservieren, ausgeben, zurückgeben – für alle Geräte, ohne Freigabe.
- **Admins (Gerätewart und Vertretung):** Stammdaten, Kalibrierdaten, Korrekturen, Stornieren fremder Reservierungen.
- Jede Änderung wird protokolliert (wer, wann, was, vorher/nachher).

Die Freigabeschleife, die es 2023 für die Laserscanner gab, war in den Interviews der meistgenannte Grund, warum Geräte an der Liste vorbei mitgenommen wurden. Wir verzichten deshalb bewusst auf Freigaben.

## 6. Technik und Betrieb

- Django-Anwendung mit SQLite (WAL-Modus) auf der bestehenden VM `intra01`, auf der auch Urlaubsplaner und Zeiterfassungs-Export laufen: gleicher Stack, gleiches Deployment-Skript, gleicher Betreuer. Zur Datenbankwahl siehe ADR-001.
- Anmeldung über unseren Identity-Provider (OIDC) wie bei den anderen Intranet-Tools; keine eigenen Passwörter.
- Überschneidungsprüfung und Anlegen der Reservierung laufen in einer Transaktion, die mit `BEGIN IMMEDIATE` startet. SQLite lässt immer nur eine Schreibtransaktion gleichzeitig zu; zwei parallele Buchungen desselben Geräts können sich deshalb nicht überholen.
- Backup: Ein Cronjob kopiert jede Nacht um 02:00 die Datei `geraetebuch.sqlite3` per rsync auf das NAS (30 Tage Aufbewahrung). Das NAS wird wöchentlich extern gesichert.
- Verfügbarkeit: kein Hochverfügbarkeits-Setup. Fällt `intra01` aus, arbeitet das Lager mit dem letzten Wochen-PDF und einer Papierliste; der Gerätewart trägt danach nach. Ein Ausfall von bis zu einem Arbeitstag ist mit den Teamleitungen abgestimmt.
- Monitoring: Der bestehende Uptime-Check für `intra01` wird um die Gerätebuch-URL erweitert.

## 7. Datenschutz

Die Ausleihhistorie ist personenbezogen. Der externe Datenschutzbeauftragte hat den Eintrag im Verarbeitungsverzeichnis geprüft. Einen Betriebsrat gibt es bei uns nicht; die Belegschaft wurde in der Teamrunde am 04.11. informiert. Nach 24 Monaten wird der Personenbezug aus der Historie entfernt, die Projektnummer bleibt erhalten. Auswertungen pro Person gibt es nicht.

## 8. Aufwand und Plan

| Paket | Personentage |
|---|---|
| Datenmodell, Geräteliste, Reservierung | 4 |
| QR-Ausgabe/-Rückgabe, Defektmeldung | 2 |
| Kalibrierung, Sammelmail, Wochen-PDF | 2 |
| Rechte, Protokoll, OIDC-Anbindung | 1 |
| Datenübernahme aus Excel (Bereinigung mit dem Gerätewart) | 2 |
| Aufkleber, Einführung | 1 |
| **Summe** | **12** |

Umsetzung durch unseren internen Entwickler (20-%-Stelle), also rund drei Monate Kalenderzeit. Pilot zuerst mit der Abteilung Vermessung (größter Gerätebestand), danach für alle.

## 9. Betrachtete Alternativen

- **Excel weiter nutzen, mit Makros:** löst weder Doppelbuchungen noch das Sperrproblem der Datei.
- **Ressourcenkalender im Groupware-System:** Buchen ginge, aber ohne Status, Standort und Kalibrierfristen; außerdem wären 64 Ressourcenpostfächer zu pflegen.
- **SaaS für Geräteverleih:** zwei Anbieter angesehen. Rund 6 € pro Nutzer und Monat, bei 42 Nutzern also gut 3.000 € im Jahr; Kalibrierfristen gibt es bei beiden erst im höheren Tarif ab 100 Nutzern. Dazu ein weiterer Login und Datenexport nur als CSV.
