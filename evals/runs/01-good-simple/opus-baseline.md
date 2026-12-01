Insgesamt ist das Konzept solide. Der Umfang ist klar abgegrenzt, die Nicht-Ziele sind sinnvoll, und die SQLite-Entscheidung ist für diese Last richtig. Den Verzicht auf Freigaben stützt eure eigene Auswertung. Es gibt aber drei Punkte, bei denen das System genau an den Problemen scheitern würde, für die ihr es baut. Die solltet ihr vor dem Start klären. Dazu kommen ein paar Lücken, die man in der Umsetzung nebenbei schließt.

## Vor dem Start klären

### 1. Die Kalibrierwarnung kommt zu spät, wie heute schon

Laut Auswertung hatten alle vier Fristüberschreitungen dieselbe Ursache: Die Frist fiel erst kurz vorher auf, und das Labor braucht drei bis vier Wochen. Das Konzept warnt 14 Tage vorher. Damit baut ihr genau diese Ursache ins System ein. Bei 14 Tagen Vorlauf kann ein Gerät die Frist praktisch nicht mehr halten.

Dazu kommt die Sperrregel. Sie blockiert erst Reservierungen, die über das Fälligkeitsdatum hinausgehen. Ein Gerät kann also bis zum Fälligkeitstag unterwegs sein, obwohl es Wochen vorher ins Labor muss.

- **Lösung:** Die Warnung sollte mindestens 6 Wochen vorher kommen, besser mit einer Laborvorlaufzeit pro Gerät. Die Sperre sollte ab „Fälligkeit minus Laborvorlauf“ greifen.
- **Offen:** Prüft „Mitnehmen“ per QR-Code ohne Reservierung die Kalibrierung überhaupt? Für das Ziel „0 Einsätze mit abgelaufener Kalibrierung“ muss ein überfälliges Gerät bei der Ausgabe gesperrt werden.

### 2. Das Backup ist kein verlässliches Backup

- **Inkonsistente Kopie:** Wenn rsync eine laufende SQLite-Datei im WAL-Modus kopiert, ist das Ergebnis nicht garantiert konsistent. Bestätigte Änderungen, die noch in der `-wal`-Datei stehen, fehlen in der Kopie. Dass es bei Urlaubsplaner und Zeiterfassung „bisher ohne Störung“ lief, heißt nur, dass noch niemand zurücksichern musste.
- **Lösung:** Erst mit `sqlite3 geraetebuch.sqlite3 ".backup ..."` oder `VACUUM INTO` einen sauberen Schnappschuss erzeugen, dann diesen per rsync kopieren. Mindestens einmal eine Rücksicherung testen.
- **Fotos fehlen:** Gesichert wird nur die Datenbankdatei. Die Fotos aus „Defekt melden“ liegen im Dateisystem und sind nicht dabei.
- **Rückfallebene zu alt:** Das Wochen-PDF ist bei einem Ausfall am Donnerstag sechs Tage alt. Wer welches Gerät hat, steht dann nicht drin. Ein täglich erzeugtes PDF kostet praktisch nichts.

### 3. Verspätete Rückgaben und spontane Mitnahmen sind nicht abgebildet

Die Überschneidungsprüfung schützt nur Reservierungen gegeneinander. Viele eurer 23 Konflikte dürften aber so entstanden sein: A behält das Gerät zwei Tage länger, und B hat ab Donnerstag reserviert. Dafür gibt es im Konzept keinen Mechanismus. Es fehlen:

- eine Erinnerung an den Ausleiher bei überschrittenem Rückgabedatum,
- eine Warnung an den nächsten Reservierer,
- eine Verlängerungsfunktion, die gegen Folgereservierungen prüft.

Auch „Mitnehmen“ ohne Reservierung ist nicht beschrieben. Muss man dabei Rückgabedatum und Projekt angeben? Wird gegen bestehende Reservierungen geprüft? Genau so haben sich Leute laut Interviews Geräte „kurz mal“ ausgeliehen. Wenn dieser Weg nur „Status: ausgegeben“ ohne Enddatum setzt, ist die Überschneidungsprüfung wirkungslos.

## Lücken, die vor dem Start benannt werden sollten

### 4. Erreichbarkeit von der Baustelle

Der meistgenannte Wunsch aus den Interviews (5 von 7) war, von der Baustelle aus zu sehen, wer welches Gerät hat. Das Konzept sagt nicht, ob `intra01` von außen erreichbar ist. Wenn das Tool nur im Intranet läuft und die Diensthandys kein VPN haben, erfüllt ihr den wichtigsten Wunsch nicht. Klärt außerdem, wie oft man sich auf dem Handy per OIDC neu anmelden muss. Wer am Regal vor der Anmeldung steht, nimmt das Gerät ohne Eintrag mit.

### 5. Der Aufwand ist zu optimistisch, und es fehlen Pakete

Diese Arbeit taucht in den 12 Personentagen nicht auf:

- CSV-Import der Projektnummern
- Job, der nach 24 Monaten den Personenbezug entfernt
- Backup-Umbau und Monitoring
- Tests
- Änderungen nach dem Pilot

Allein „nächsten freien Zeitraum oder gleichwertiges Gerät vorschlagen“ braucht ein Modell dafür, welche Geräte gleichwertig sind. Realistisch sind eher 20 bis 25 Personentage. Bei einer 20-%-Stelle sind das 5 bis 6 Monate statt 3, ohne jeden Puffer.

Das teuerste Problem (Kalibrierung, ca. 3.200 € in einem Fall) wartet damit bis 2027. Tragt die Fristen der 18 Geräte deshalb jetzt in einen gemeinsamen Kalender ein, mit Erinnerung 6 Wochen vorher. Das kostet eine Stunde.

### 6. Ausfälle der geplanten Jobs bleibt unbemerkt

Überwacht wird nur, ob die URL erreichbar ist. Fällt der 07:00-Job aus, kommt keine Mail. Das sieht genauso aus wie „nichts fällig“, und so entstehen wieder Fristüberschreitungen. Abhilfe:

- Die Sammelmail auch bei null Treffern verschicken.
- Für den Mail-Job, den CSV-Import und das Backup jeweils ein Lebenszeichen ins Monitoring geben.

### 7. Pilot nach Abteilung

Wenn Vermessung und andere Abteilungen Geräte teilen, etwa die Baustellen-Laptops, gibt es während des Pilots zwei Wahrheiten: Excel und das Gerätebuch. Dann entstehen Doppelbuchungen. Pilotiert besser nach Gerätegruppe statt nach Abteilung, oder stellt fest, dass die Bestände wirklich getrennt sind. Legt auch einen Stichtag fest, an dem Excel und Whiteboard abgeschaltet werden.

## Technik (ADR und Abschnitt 6)

- **`BEGIN IMMEDIATE` passiert in Django nicht von selbst.** `transaction.atomic()` startet bei SQLite standardmäßig eine verzögerte Transaktion. Ab Django 5.1 setzt ihr `"OPTIONS": {"transaction_mode": "IMMEDIATE"}`, bei älteren Versionen braucht ihr einen Workaround. Sonst gibt es bei parallelen Buchungen „database is locked“-Fehler, die ihr nicht seht. Zusätzlich einen `timeout` setzen. Ausgabe und Rückgabe per QR brauchen dieselbe Transaktion wie die Reservierung.
- **„Umzug auf PostgreSQL in einem Personentag“ stimmt nur für die Daten.** Der Schutz vor Doppelbuchungen beruht darauf, dass SQLite nur einen Schreiber gleichzeitig zulässt. Unter PostgreSQL braucht ihr dafür `select_for_update` oder einen Exclusion Constraint. Das gehört als Konsequenz ins ADR.
- **Der Wechsel-Auslöser „Sperrwartezeit über 1 s im Log“ wird nirgends gemessen.** Ohne eigene Messung gibt es diesen Logeintrag nicht.

## Datenschutz

Das Protokoll (wer, wann, vorher/nachher), die Sammelmails und die Fotos enthalten ebenfalls Personenbezug. Wenn ihr nach 24 Monaten nur die Ausleihhistorie bereinigt, steht alles weiter im Änderungsprotokoll. Die Löschregel muss das Protokoll einschließen. Das sollte der Datenschutzbeauftragte bestätigen.

## Kleinere Punkte

- **Überzogene Begründung:** Das Konzept nennt die Laserscanner-Freigabe den „meistgenannten Grund“ für Mitnahmen ohne Eintrag. Laut Auswertung haben das zwei von sieben Befragten gesagt. Die Entscheidung bleibt richtig, die Begründung sollte aber genau sein.
- **Gehortete Reservierungen:** Ohne Freigabe gibt es weder eine Höchstdauer noch eine automatische Freigabe nicht abgeholter Reservierungen. Die zwei Laserscanner sind dafür das wahrscheinlichste Ziel.
- **Zubehör und Sets:** Wird ein Tachymeter mit Stativ und Akkus als Set oder einzeln gebucht? Ein Teil der „nicht auffindbaren“ Fälle dürften fehlende Zubehörteile sein.
- **Messbarkeit:** Für „> 90 % ohne Rückfrage“ und „−50 % Pflegeaufwand“ ist nicht festgelegt, wie gemessen wird. Ohne Ausgangswert und Methode lassen sich diese Ziele nach 6 Monaten nicht prüfen.
- **Personen:** Wer ist die Vertretung des Gerätewarts? Und wenn Entwicklung und VM-Betreuung dieselbe 20-%-Person sind: Wer stellt `intra01` wieder her, wenn sie im Urlaub ist? Der abgestimmte Ausfall von „bis zu einem Arbeitstag“ hängt an dieser einen Person.

Wenn ihr Punkt 1 bis 3 vor dem Start klärt und 4 bis 7 in den Plan aufnehmt, ist das Konzept umsetzbar. Den Rest könnt ihr während der Umsetzung erledigen.