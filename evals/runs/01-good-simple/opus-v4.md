**Urteil: `PASS WITH CONDITIONS`**

Das Konzept passt zum Problem und ist nicht zu groß geraten. Die Auswertung zeigt als Hauptursachen fehlende Sichtbarkeit und fehlende Fristenüberwachung, und genau dort setzt das Konzept an. Zwei Punkte müsst ihr vor dem Start nächste Woche im Konzept korrigieren:

- Die Kalibrierüberwachung wiederholt in der jetzigen Form genau den Fehler, der 2025 die vier Fristüberschreitungen verursacht hat.
- Das geplante Backup kann still Daten verlieren.

Beide Korrekturen sind begrenzt. Architektur und Umfang bleiben, wie sie sind, und eine zweite Review ist nicht nötig.

## Findings

**F1 · P1 · Konfidenz hoch · Anforderungen/Kalibrierung: Die Vorwarnzeit ist kürzer als die Laborlaufzeit, und die Sperre greift nur bei Reservierungen**
- Belege:
  - In `auswertung-ist-zustand.md` (Zahlen 2025) steht zur Ursache aller vier Fälle: „Die Frist fiel erst kurz vorher auf, und das Gerät ging zu spät ins Labor.“ Das Labor braucht laut derselben Stelle „drei bis vier Wochen“.
  - In `konzept-geraetebuch.md` §4.4 meldet die Sammelmail Geräte, die „in den nächsten 14 Tagen fällig werden“.
  - Gesperrt wird nur das Anlegen von *Reservierungen*. Für „Mitnehmen“ per QR (§4.3) und für verspätete Rückgaben ist keine Prüfung beschrieben.
- Auswirkung:
  - 14 Tage Vorlauf bei 3–4 Wochen Laborzeit heißt: Jedes Gerät mit Kalibrierpflicht fällt planbar bis zu einem halben Monat aus. Oder man setzt es „kurz mal“ trotzdem ein. Das ist genau das Muster, das 2025 die Wiederholungsmessung für ca. 3.200 € ausgelöst hat.
  - Das Ziel „0 Einsätze mit abgelaufener Kalibrierung“ (§2) ist so nicht erreichbar. Spontane Ausgaben ohne Reservierung und überzogene Ausleihen sind nicht abgedeckt.
- Maßnahme:
  - Vorwarnzeit auf mindestens Laborlaufzeit plus Puffer setzen, z. B. 6 Wochen, und pro Gerät einstellbar machen.
  - Ab „Fälligkeit minus Laborzeit“ keine neuen Reservierungen mehr zulassen.
  - Die gleiche Prüfung beim „Mitnehmen“ ausführen.
  - Ausgegebene Geräte, deren Frist während der Ausleihe abläuft, in die Sammelmail aufnehmen und die Ausleihenden direkt anschreiben.

**F2 · P1 · Konfidenz hoch · Betrieb/Datenverlust: Das nächtliche rsync der laufenden SQLite-Datei ist kein verlässliches Backup**
- Beleg: `konzept-geraetebuch.md` §6: „Ein Cronjob kopiert jede Nacht um 02:00 die Datei `geraetebuch.sqlite3` per rsync auf das NAS“. ADR-001: „SQLite im WAL-Modus“.
- Auswirkung (allgemeines SQLite-Wissen, nicht aus den Unterlagen): Im WAL-Modus liegen bestätigte Transaktionen bis zum Checkpoint in der separaten Datei `-wal`. Wer nur die Hauptdatei kopiert, bekommt eine Kopie, der diese Daten fehlen. Läuft der Checkpoint während des Kopierens, kann die Kopie sogar beschädigt sein. Das fällt erst beim Wiederherstellen auf, also im Ernstfall. Dass die beiden anderen Tools „ohne datenbankbezogene Störung“ laufen, beweist nicht, dass ihr Backup sich wiederherstellen lässt.
- Maßnahme:
  - Zuerst mit `sqlite3 geraetebuch.sqlite3 ".backup …"` oder `VACUUM INTO` eine konsistente Kopie erzeugen und erst diese per rsync übertragen.
  - Vor dem Go-live einmal eine Wiederherstellung testen.
  - Urlaubsplaner und Zeiterfassungs-Export gleich mit prüfen.

**P2/P3**
- **P2 · Doppelbuchungen bei spontaner Ausgabe:** „Mitnehmen“ (§4.3) braucht kein Enddatum und keine Prüfung auf Überschneidung. Wer ohne Reservierung ein Gerät mitnimmt, das morgen reserviert ist, erzeugt genau den Konflikt, der unter 5 pro Halbjahr fallen soll. Beim Mitnehmen deshalb ein voraussichtliches Rückgabedatum verlangen und dieselbe Prüfung wie bei Reservierungen ausführen. Für überfällige Rückgaben eine Erinnerung einbauen, wenn das Gerät als Nächstes reserviert ist.
- **P2 · Rückfallebene veraltet:** Das Wochen-PDF ist bei einem Ausfall am Donnerstag sechs Tage alt, und die Reservierungen dieser Woche fehlen darin. Für das abgestimmte Ziel „ein Arbeitstag Ausfall“ reicht das nicht. Ein tägliches PDF kostet praktisch nichts mehr.
- **P2 · `BEGIN IMMEDIATE` unter Django:** Djangos `atomic()` startet bei SQLite standardmäßig eine verzögerte Transaktion (`BEGIN DEFERRED`). Nur mit `OPTIONS["transaction_mode"] = "IMMEDIATE"` (ab Django 5.1) oder eigenem SQL startet sie mit `BEGIN IMMEDIATE`, wie §6 es beschreibt. Ohne das gibt es bei parallelen Buchungen keine Doppelbuchung, aber `database is locked`-Fehler. Dazu gehört ein `busy_timeout`. Allgemeines Wissen, bitte an der eingesetzten Version prüfen.
- **P2 · Löschkonzept unvollständig:** Nach 24 Monaten wird der Personenbezug laut §7 nur „aus der Historie“ entfernt. Das Änderungsprotokoll in §5 („wer, wann, was, vorher/nachher“) enthält dieselben Personendaten und muss mit einbezogen werden. Die 30 Tage Backup sind vertretbar, sollten aber im Verarbeitungsverzeichnis stehen.
- **P2 · Pilot nach Abteilung:** Leihen Bauphysik oder Akustik dieselben Geräte wie Vermessung, gibt es während des Pilots zwei Wahrheiten, nämlich Tool und Excel. Den Pilot deshalb über einen geschlossenen Gerätebestand zuschneiden oder ab Pilotstart Excel für diese Geräte sperren.

## Experimente
- **Wiederherstellung testen:**
  - Hypothese: Die heutige rsync-Kopie der Urlaubsplaner-Datenbank lässt sich vollständig wiederherstellen.
  - Methode: Kopie vom NAS auf eine Test-VM einspielen, `PRAGMA integrity_check` ausführen und die letzten Einträge mit dem Live-System vergleichen.
  - Bestanden, wenn `ok` herauskommt und alle Einträge bis zum Backup-Zeitpunkt vorhanden sind.
  - Aufwand: etwa 1 Stunde.

## Behalten
- **SQLite statt PostgreSQL:** Die Zahlen im ADR rechnen sich nach: 1.140 Ausleihen × 3 Schreibvorgänge ergeben ca. 3.500 pro Jahr, 14 Ausleihen am Montagmorgen × 3 ergeben ca. 40 an einem Vormittag. Dazu derselbe Betriebsablauf wie bei den bestehenden Tools. PostgreSQL brächte hier nur Betriebsaufwand.
- **Keine Freigaben:** Zwei von sieben Befragten haben wegen der früheren Freigabe Geräte ohne Eintrag mitgenommen. Die Auswertung kommt zu dem Schluss „nicht fehlende Kontrolle“.
- **Weboberfläche mit QR statt App:** Laut den Interviews wünscht sich niemand eine App, und alle haben ein Diensthandy mit Kamera.
- **Abgrenzung des Umfangs** (keine Kostenverrechnung, keine ERP-Anbindung, keine Wartungsplanung außer Kalibrierung): Das hält 12 Personentage realistisch.
- **Vertretung in der Sammelmail:** Das erfüllt direkt den Wunsch des Gerätewarts, dass Fristen in seinem Urlaub nicht liegen bleiben.

## Offene Fragen
- **Zwischenlösung:** Bei einer 20-%-Stelle dauert die Umsetzung rund drei Monate. Wollt ihr für die 18 Geräte mit Kalibrierpflicht sofort Kalendererinnerungen mit 6 Wochen Vorlauf anlegen? Das Kalibrierrisiko ist das einzige mit nachgewiesenen Kosten.
- **Sichtbarkeit der Historie:** Wer darf die komplette Ausleihhistorie eines Geräts mit Namen sehen, alle Mitarbeitenden oder nur die Admins? Daran hängt, ob „keine Auswertungen pro Person“ in der Praxis eingehalten wird.
- **Fehlende Projektnummer:** Was passiert, wenn eine neue Projektnummer noch nicht im nächtlichen CSV steht? Ist dann bis zum nächsten Tag keine Reservierung möglich?
- **Aufwandsschätzung:** 1 Personentag für Rechte, Protokoll und OIDC und kein Puffer für Rückmeldungen aus dem Pilot sind knapp. Wer entscheidet, was entfällt, wenn es länger dauert?