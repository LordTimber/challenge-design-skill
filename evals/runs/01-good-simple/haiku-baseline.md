# Schonungslose Durchsicht: Gerätebuch-Konzept, ADR-001 und Auswertung

Ich habe alle drei Dokumente gelesen und nichts geändert. Das Konzept ist in der Struktur brauchbar, hat aber mehrere Punkte, die ich vor der Umsetzung nicht durchgehen lassen würde.

## Go-live-Blocker

1. **Die Kalibrierwarnung kommt zu spät, und das Konzept wiederholt die Ursache der Fristüberschreitungen.** Die Auswertung sagt klar, die vier Überschreitungen entstanden, weil die Frist kurzfristig auffiel und das Gerät zu spät ins Labor ging. Das Labor braucht inklusive Versand drei bis vier Wochen. Die Sammelmail warnt aber erst 14 Tage vorher. Damit ist eine rechtzeitige Versendung schon strukturell ausgeschlossen. Nötig sind eine Vorwarnung nach etwa 8 bis 10 Wochen, ein Status „Kalibrierung beauftragt“ und eine Eskalation, wenn bis dahin nichts passiert ist.

2. **Das Ziel „0 Einsätze mit abgelaufener Kalibrierung“ wird vom Konzept nicht erreicht.** Reservierungen werden nur bei Anlage gegen die Fälligkeit geprüft. Bestehende Reservierungen laufen weiter und stehen nur in der Mail. Die Ausgabe per QR („Mitnehmen“) ist ohne Reservierung möglich und wird gar nicht geprüft. Ein Gerät mit abgelaufener Kalibrierung lässt sich also ungehindert mitnehmen.

3. **Die Ausgabe prüft nicht, ob das Gerät frei ist.** Die Überschneidungsprüfung gilt laut Konzept nur für Reservierungen. Ob „Mitnehmen“ bei einem anderweitig reservierten Gerät gesperrt wird, steht nirgends. Damit bleibt genau das Doppelbuchungsproblem bestehen, das die Konflikte verursacht.

4. **Der Zugriff von der Baustelle ist ungeklärt.** Fünf von sieben Befragten wollen von der Baustelle aus sehen, wer das Gerät hat. `intra01` ist aber ein Intranet-Server. Das Konzept sagt nicht, wie das Handy dorthin kommt, etwa per VPN. Ohne Antwort fällt der wichtigste Nutzungsfall aus, und die Rückgabe auf der Baustelle ist nicht möglich.

5. **Der Parallelbetrieb mit Excel ist nicht geplant.** Es gibt keine Stichtagsregel, keine Abschaltung der Datei und keine Aussage, welche Quelle gilt, solange beide existieren. Während eines Übergangs entstehen so zwei Wahrheiten, und die Doppelbuchungen gehen weiter.

6. **Das Backup ist fehlerhaft.** Ein `rsync` von `geraetebuch.sqlite3` bei aktivem WAL-Modus kopiert nicht zwingend die Transaktionen aus der `-wal`-Datei. Das Backup kann also inkonsistent sein. Richtig wäre eine konsistente Sicherung mit `sqlite3 .backup` oder `VACUUM INTO`. Zusätzlich fehlen die Defektfotos. Sie liegen außerhalb der SQLite-Datei und sind im Backup nicht erfasst. Wiederherstellung wurde nie getestet, und ein RPO von 24 Stunden wird nicht genannt.

7. **Die Überwachung erkennt die kritischen Jobs nicht.** Der Uptime-Check prüft nur, ob die URL antwortet. Ob der 07:00-Job für die Kalibriermail, das Freitags-PDF oder das 02:00-Backup gelaufen ist, merkt niemand. Ein stiller Ausfall der Kalibriermail ist der wahrscheinlichste Fehler, und er bliebe unbemerkt. Nötig sind Heartbeats oder ein Dead-Man's-Switch.

8. **Datenschutz ist nicht zu Ende gedacht.** Die 24-Monats-Löschung deckt nur die Historie ab. Nicht erfasst sind das Änderungsprotokoll (wer, wann, was), die Defektfotos, die Mail-Logs, die Backups auf dem NAS und die extern gesicherten Kopien, die länger aufbewahrt werden. Außerdem liegt das Freitags-PDF mit Personenbezug auf dem Fileserver, und niemand hat geprüft, wer Zugriff auf den Lager-Ordner hat. Die Aussage „Auswertungen pro Person gibt es nicht“ passt schlecht zum Wunsch „wer hat das Gerät gerade“. Die Aussage „Kein Betriebsrat, Belegschaft informiert“ ersetzt keine Prüfung der Informationspflichten. Das gehört zum Datenschutzbeauftragten.

## Konzept im Einzelnen

- **Falsche Behauptung über die Interviews.** Das Konzept nennt die Freigabeschleife den „meistgenannten Grund“ für Mitnahmen ohne Eintrag. Die Auswertung sagt dagegen: Zwei von sieben Befragten haben das offen zugegeben. Die Schlussfolgerung „wir verzichten bewusst auf Freigaben“ stützt sich damit auf eine Übertreibung.
- **Die Auswertung widerspricht sich selbst.** Ihre Folgerung lautet „nicht fehlende Kontrolle“. Ein Konzept ohne jede Ausgabeprüfung schafft aber genau dort keine Kontrolle, wo die Mitnahmen ohne Eintrag stattfinden.
- **Adoption fehlt komplett.** Die Ziele hängen daran, dass jeder bei jeder Ausgabe und Rückgabe scannt. Es gibt keinen Plan, wie das durchgesetzt wird, außer „Aufkleber, Einführung: 1 Personentag“. Das Ziel „Wo ist Gerät X ohne Rückfrage in über 90 % der Fälle“ hat weder Baseline noch Messmethode.
- **Keine Überfälligkeit.** Wenn ein Gerät nicht zurückgegeben wird, bleibt der Status „ausgegeben“ ohne Erinnerung. Das untergräbt das Ziel der Auffindbarkeit.
- **Status „in Kalibrierung“ ist nicht beschrieben.** Wer setzt ihn, wann geht das Gerät raus, wer quittiert die Rückkehr?
- **Abhängigkeit vom nächtlichen CSV-Export.** Projektnummern kommen aus einem Export, den man nicht kontrolliert. Es fehlt ein Umgang mit Formatänderungen und ungültigen Projektnummern. Ob Reservierungen für abgeschlossene Projekte möglich sind, bleibt offen.
- **Aufwand ist knapp kalkuliert.** 12 Personentage bei 20 % Stelle ergeben etwa drei Monate ohne jeden Puffer. Tests, Abnahme, Schulung, Parallelbetrieb und Betrieb sind nicht eingeplant. Der Betreuer ist laut ADR derselbe, der auch Urlaubsplaner und Zeiterfassungs-Export betreut. Das ist ein Ein-Personen-Risiko.
- **Die SaaS-Kalkulation ist unvollständig.** Gegengerechnet werden 3.000 € Lizenz pro Jahr. Die interne Arbeitszeit für Bau und Betrieb fehlt, ebenso eine Aussage über drei bis fünf Jahre. Die Behauptung, Kalibrierfristen gebe es erst ab 100 Nutzern, ist nicht belegt.
- **Die Wochen-PDF als Fallback ist schwach.** Sie entsteht nur freitags. Fällt `intra01` am Montag aus, sind bis zu einer Woche Buchungen und Rückgaben nicht sichtbar.
- **Kleinere Widersprüche.** Die Abstimmung nennt Gerätewart, Vermessung und Bauphysik, aber nicht Akustik, obwohl Akustik befragt wurde. Die Abstimmung mit „Teamleitungen“ zum Ausfall-Puffer wird genannt, obwohl sie in der Liste fehlt.

## ADR-001

- **Die Begründung trägt.** Die Last ist gering, und ein weiterer Datenbankdienst wäre tatsächlich Aufwand. Das Kernargument ist plausibel.
- **`BEGIN IMMEDIATE` ist nicht selbstverständlich.** Django startet Transaktionen standardmäßig nicht mit `IMMEDIATE`. Ohne `OPTIONS: {"transaction_mode": "IMMEDIATE"}` (Django 5.1 und neuer) oder eigenes SQL entsteht bei zwei parallelen Buchungen ein `SQLITE_BUSY`, und die Serialisierung, auf die das Konzept baut, greift nicht. Das muss getestet werden.
- **Die Überschneidung ist nur auf Anwendungsebene gesichert.** SQLite kennt keine Exclusion-Constraints. Die Prüfung muss im Modell, also in `save()` oder `clean()`, stehen und nicht nur in der View. Sonst umgeht die Django-Admin sie. Das fehlt im ADR.
- **Der Auslöser für einen Wechsel ist nicht messbar.** „Sperrwartezeiten über 1 s im Log“ setzt Logging voraus, das weder geplant noch beschrieben ist.
- **Die Migrationsschätzung ist optimistisch.** „Ein Personentag“ für den Umzug auf PostgreSQL ohne Test, Cutover und Rollback ist zu knapp.
- **Es gibt keinen Alternativenabschnitt.** Ein ADR sollte etwa PostgreSQL auf einem anderen Host oder eine gemeinsame Instanz für alle drei Tools abwägen.

## Auswertung

- **Die Stichprobe ist dünn.** Sieben Kurzinterviews von etwa 30 regelmäßigen Nutzern, ohne Auswahlbegründung, werden als „Hauptursachen“ dargestellt.
- **Die Basisdaten sind unsicher.** Die Zahlen stammen aus der Excel-Datei, die laut Interviews morgens oft gesperrt ist und manuell gepflegt wird. Die 23 Konflikte sind nicht nach Doppelbuchung und nicht auffindbar aufgeschlüsselt. Genau diese Aufteilung würde zeigen, welcher Teil des Konzepts wirkt.
- **Die Mitnahmen ohne Eintrag werden nicht quantifiziert.** Das ist die wichtigste Ursache, die das Konzept adressiert, und sie bleibt eine Anekdote.
- **Die Kosten fehlen.** Es gibt nur eine Wiederholungsmessung mit etwa 3.200 €. Die übrigen drei Überschreitungen und die Konflikte werden nicht bewertet, also fehlt der Business Case für 12 Personentage plus Betrieb.

## Was trägt

Die Entscheidung, Freigaben zu streichen, ist nur dann vertretbar, wenn die Ausgabe hart auf Verfügbarkeit und Kalibrierung prüft. Die Priorisierung nach Sichtbarkeit und Fristen ist richtig. Die SQLite-Entscheidung ist für die Last vernünftig, solange die oben genannten Punkte geklärt sind.

Vor Beginn der Umsetzung würde ich die Punkte 1 bis 7 als Pflicht klären und die Excel-Stichtagsregel sowie den Baustellenzugriff vorab entscheiden. Der Datenschutz gehört in die Hände des Datenschutzbeauftragten, bevor gebaut wird.