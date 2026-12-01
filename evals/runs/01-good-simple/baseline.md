# Kritik am Gerätebuch-Konzept, ADR-001 und der Ist-Auswertung

Ich habe alle drei Dokumente gelesen. Die Grundentscheidungen halte ich für tragfähig: SQLite bei dieser Last, kein Freigabeprozess und der Verzicht auf eine native App. Die Probleme liegen woanders. Sortiert nach dem, was vor dem Start geändert werden sollte:

## Muss vor Umsetzungsbeginn geklärt werden

**1. Die Kalibrierwarnung wiederholt die Ursache der vier Fristüberschreitungen.**
- Laut Auswertung sind alle vier Überschreitungen gleich entstanden: Die Frist fiel zu spät auf, und das Gerät ging zu spät ins Labor.
- Das Labor braucht 3 bis 4 Wochen. Das Konzept warnt aber nur 14 Tage vorher (Abschnitt 4, Punkt 4). Das ist zu spät, und jedes Gerät würde mit dem System genauso zu spät ins Labor gehen wie heute.
- Das Ziel "0 Einsätze mit abgelaufener Kalibrierung" ist so nicht erreichbar.
- Die Vorlaufzeit muss mindestens 6 Wochen betragen, also Laborzeit plus Puffer.
- Es braucht eine Eskalation, wenn nach der ersten Mail nichts passiert. Eine tägliche Sammelmail an zwei Personen wird erfahrungsgemäß ignoriert.
- Ein "Zum Labor geschickt"-Workflow fehlt, der das Gerät planbar auf "in Kalibrierung" setzt.
- Die Reservierungssperre greift erst am Fälligkeitsdatum. Reservierungen, die ins Labor-Fenster fallen, werden nicht verhindert.

**2. Die Ausgabe ist nicht gegen abgelaufene Kalibrierung abgesichert.**
- Gesperrt wird nur das Anlegen einer Reservierung. Was passiert bei "Mitnehmen" per QR-Scan ohne Reservierung, oder bei einem Gerät mit abgelaufener Frist?
- Das steht nirgends. Das Ziel 0 betrifft aber genau die Einsätze.
- Die Ausgabe muss bei überfälliger Kalibrierung hart blockiert werden, mit einer Admin-Ausnahme, die protokolliert wird.

**3. Das Backup ist so wahrscheinlich kaputt (Abschnitt 6).**
- `rsync` auf die laufende SQLite-Datei im WAL-Modus liefert keine konsistente Kopie. Das WAL-File fehlt oder passt nicht zur Hauptdatei, und die Kopie kann korrupt sein oder Transaktionen verlieren. Bei einer Nachtkopie fällt das erst im Ernstfall auf.
- Richtig wäre `sqlite3 … ".backup"` oder `VACUUM INTO` in eine Temp-Datei und dann rsync.
- Ein Restore-Test fehlt im Plan.
- Die Defekt-Fotos (Upload-Verzeichnis) liegen nicht in der DB und werden gar nicht gesichert.
- Prüfen sollte man außerdem, ob die Kopie von Urlaubsplaner und Zeiterfassung, die dort seit 2022 laufen, dasselbe Problem hat.

**4. `BEGIN IMMEDIATE` ist keine Selbstverständlichkeit (Abschnitt 6).**
- Django öffnet Transaktionen bei SQLite standardmäßig als `BEGIN` (deferred). Ein `atomic()`-Block mit erst Lesen und dann Schreiben kann dann mit "database is locked" abbrechen, statt zu warten.
- Seit Django 5.1 gibt es `OPTIONS: {"transaction_mode": "IMMEDIATE"}`. Davor braucht es einen Workaround. Welche Django-Version läuft auf `intra01`? Das muss vor Tag 1 feststehen.
- Der Auslöser im ADR ("Sperrwartezeiten über 1 s im Log") ist so nicht messbar. Django loggt Lock-Waits nicht. Dort gibt es nur Fehler nach dem Busy-Timeout. Nennt man den Auslöser, muss man auch sagen, wo er gemessen wird.

## Gravierende Lücken in der Fachlogik

**5. Der Reservierungslebenszyklus ist unterspezifiziert.**
- **No-Show:** Wird eine Reservierung nie abgeholt, bleibt das Gerät blockiert. Es braucht eine Verfallsregel. Sonst reserviert jemand "vorsichtshalber" beide Laserscanner für zwei Wochen.
- **Verlängerung und Überfälligkeit:** Nichts regelt, was bei überzogener Rückgabe passiert, wenn das Gerät schon für den Nächsten reserviert ist. Es gibt keine Überfälligkeitsmail und keine Verlängerung. Das erzeugt genau die Konflikte "nicht auffindbar", die das Ziel 1 reduzieren soll.
- **Ausgabe gegen fremde Reservierung:** Darf jemand ohne Reservierung ein Gerät mitnehmen, das morgen jemand anderes reserviert hat? Offen.
- **Ausgabe ohne Reservierung** ist im MVP nirgends beschrieben, obwohl sie der Normalfall am Montagmorgen sein dürfte.

**6. Das Konzept löst das Umgehungsproblem nicht, es verlagert es nur.**
- Die Interviews zeigen: Geräte werden "kurz mal" ohne Eintrag mitgenommen. Der Verzicht auf Freigaben nimmt einen Grund weg. Ein QR-Scan am Handy ist aber immer noch ein Schritt, den man auslassen kann.
- Es gibt keinen Mechanismus für den Fall, dass das Gerät faktisch woanders ist als im System. Möglich wären eine Inventur-Stichprobe, eine Aufforderung "Wer hat X?" oder ein einfacher "Ich habe es gerade"-Eintrag.
- Das Ziel "> 90 % ohne Rückfrage beantwortbar" hat keine Messmethode und keine Baseline. Wer zählt die Rückfragen, und wo?

**7. Die Baseline für die Erfolgskriterien ist unsicher.**
- Die 23 Konflikte sind "dokumentierte" aus Störungsnotizen eines Einzelnen. Wegen der Mitnahmen ohne Eintrag ist die Dunkelziffer unbekannt.
- Das neue System macht Konflikte sichtbar, die Zahl kann nach der Einführung also steigen, obwohl es besser wird. Das Ziel "< 5 pro Halbjahr" ist damit nicht sauber prüfbar.
- Die Auswertung stammt außerdem aus 2025 und wurde im Oktober 2026 erstellt. 2026 bis heute fehlt, obwohl die Daten vorliegen müssten.
- Es wurden 7 Personen von 42 befragt, alle Ingenieure, dazu der Gerätewart. Die Aussage "5 von 7" taugt als Stimmungsbild, nicht als Beleg. Laptop-Nutzer und Büro-Rollen fehlen. Der Pilot mit der Vermessung bildet das teilweise ab, ist aber auch voreingenommen.

**8. Das Ziel "−50 % Pflegeaufwand" ist ungeprüft.**
- Das System erzeugt neue Pflege: Stammdaten, Kalibrierdaten, Korrekturen, Stornos, Fotos auswerten, Sammelmails abarbeiten. Dem steht keine Schätzung gegenüber.
- Der Aufwand für Bereinigung und Einführung ist mit 2 und 1 PT dünn angesetzt (siehe 9).

## Aufwand, Betrieb, Risiko

**9. 12 Personentage sind knapp bis unrealistisch.**
- Im Plan fehlen Tests, Fehlerbehebung nach dem Pilot, Mobil-UX-Feinschliff, Foto-Upload samt Speicherung, PDF-Layout, die Pflege des Projektnummern-Imports und jeglicher Puffer.
- Mit einer einzelnen Person bei 20 % bedeutet jede Krankheitswoche oder jedes Tagesgeschäft eine Verzögerung. Die 3 Monate Kalenderzeit sind der Best Case, nicht der Plan.
- Die Betriebskosten fehlen im Vergleich mit dem SaaS-Angebot: Die rund 3.000 € pro Jahr stehen den 12 PT plus laufender Wartung, Updates und Betreuung gegenüber. Ohne diese Zahl ist die Alternativenbetrachtung einseitig.

**10. Das Bus-Faktor-Risiko wird heruntergespielt.**
- Der "gleiche Betreuer" ist eine Person mit 20 %-Stelle, die Entwicklung und Betrieb von drei Tools verantwortet. Das ist kein Vorteil, sondern ein Einzelrisiko. Es braucht mindestens einen dokumentierten Restore und eine benannte Vertretung.

**11. Die Ausfallrückfallebene ist schwächer als dargestellt.**
- Das Wochen-PDF ist am Donnerstag bis zu 6 Tage alt. Reservierungen und der Aufenthalt der Geräte stimmen dann nicht mehr. Die Papierliste und das Nachtragen bergen die gleichen Fehler, die man loswerden will.
- "Bis zu ein Arbeitstag Ausfall ist abgestimmt" gilt nur, wenn die Wiederherstellung wirklich in einem Tag klappt. Das ist ungetestet (siehe 3).

**12. Die Baustelle hat nicht immer Netz.**
- Das Konzept setzt Smartphone-Web mit QR-Scan voraus. Es nennt aber keinen Umgang mit schlechtem oder fehlendem Mobilfunk bei Ausgabe oder Rückgabe, etwa einen einfachen Offline-Fallback oder Nachtragen. Das trifft besonders den Fall, dass ein Gerät auf der Baustelle zurückgegeben wird.
- Die Aufkleber müssen auf Zubehörteilen und Messgeräten im Außeneinsatz halten (Material, Position). Eine Ersatzwarteschleife fehlt.

## Datenschutz und Kleinkram

**13. Datenschutz-Lücken.**
- Die Anonymisierung nach 24 Monaten ist nur für die "Historie" beschrieben. Gilt sie auch für das Änderungsprotokoll ("wer, wann, was"), für die Defekt-Fotos und für Backups?
- Der Admin sieht die Historie mit Namen. "Auswertungen pro Person gibt es nicht" ist eine Zusage ohne technische Absicherung.
- "Kein Betriebsrat, in der Teamrunde informiert" ist formal in Ordnung, sollte aber schriftlich festgehalten sein.

**14. Projektnummern kommen aus einem nächtlichen CSV.**
- Ein neues Projekt ist bis zum nächsten Tag nicht buchbar. Es fehlt ein Fallback (Freitext oder Nachpflege) und eine Fehlerbehandlung, wenn der Export ausfällt oder sich das Format ändert.

**15. Kleinere Konsistenzfragen.**
- Die Statusliste kennt kein "verloren/nicht auffindbar", obwohl das einer der gemessenen Konflikttypen ist.
- Ein Inventarnummern-Schema für die URL `/g/<Inventarnummer>` samt Umgang mit Ersatz und Ausmusterung fehlt.
- Die Datenübernahme aus der Excel-Datei ist mit 2 PT angesetzt. Ob die Daten dort sauber sind, ist unbekannt. Ein früher Probeimport würde das klären.

## Was ich vor Umsetzungsbeginn ändern würde
1. Kalibrierlogik: Vorlauf mindestens 6 Wochen, Eskalation, Labor-Workflow und harte Ausgabesperre (Punkte 1 und 2).
2. Backup korrigieren (`.backup`), Fotos einbeziehen, Restore einmal wirklich testen (Punkt 3).
3. Django-Version und `BEGIN IMMEDIATE` klären (Punkt 4).
4. Reservierungslebenszyklus nachspezifizieren: No-Show, Überfälligkeit, Verlängerung, Ausgabe ohne Reservierung (Punkt 5).
5. Messmethoden und Baseline für die vier Ziele festlegen, mit 2026er Daten (Punkte 6 bis 8).
6. Aufwand mit Puffer neu planen und Betriebskosten gegen SaaS rechnen (Punkte 9 und 10).

Die übrigen Punkte können parallel zur Umsetzung geklärt werden.