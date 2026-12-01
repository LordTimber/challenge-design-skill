**Verdict: PASS WITH CONDITIONS**

Die Grundentscheidungen halten: SQLite, der Verzicht auf Freigaben, der bewusst enge Scope. Die Kalibrierlogik hat aber einen Konstruktionsfehler, der das Ziel „0 abgelaufene Kalibrierungen" praktisch unerreichbar macht. Sie ist vor Beginn der Umsetzung zu korrigieren. Das ist begrenzt und braucht keine zweite Review. Das Backup-Verfahren und der Wechsel von Ausgabe und Rückgabe (Mitnehmen) gegen Reservierungen sind ebenfalls vorher festzuziehen (F2 bis F4). Nach den Korrekturen kann die Umsetzung starten.

## Findings

**F1 · P1 · confidence high · Anforderungen: Die Kalibrierwarnung kommt später, als das Labor braucht**
- Evidence: Konzept §4.4 warnt 14 Tage vor Fälligkeit. Die Auswertung (Zahlen 2025) nennt für das Labor „drei bis vier Wochen" inklusive Versand und führt alle vier Überschreitungen darauf zurück, dass die Frist „erst kurz vorher" auffiel. Konzept §2 setzt als Ziel „0 Einsätze mit abgelaufener Kalibrierung".
- Impact: Mit einem Vorlauf von 14 Tagen (Sammelmail) gegenüber 21 bis 28 Tagen Laborzeit ist die Frist beim ersten Hinweis schon nicht mehr zu halten. Das System würde genau den Fehler von 2025 reproduzieren, nur mit Mail. Hinzu kommt: Die Reservierungssperre greift nur, wenn das Reservierungsende nach dem Fälligkeitsdatum liegt. Die Laborzeit (Gerät weg ab Fälligkeit minus ca. 4 Wochen) blockiert das Gerät nicht. Es lässt sich also reservieren und ausgeben, obwohl es zum Labor müsste. Ausgabe per QR ohne Reservierung prüft die Kalibrierung gar nicht.
- Action:
  - Vorlauf auf mindestens 6 Wochen setzen: erste Mail bei 6 Wochen, Eskalation bei 4 und 2 Wochen, auch an die Vertretung.
  - Statt Tagesmail eine wöchentliche Mail mit Eskalationsstufen verschicken. Bei etwa 18 Geräten ist eine tägliche Wiederholung nur Rauschen.
  - Für jedes kalibrierpflichtige Gerät ein geplantes Kalibrierfenster (Fälligkeit minus Laborzeit bis Fälligkeit) als blockierte Zeit führen.
  - „Mitnehmen" bei abgelaufener Kalibrierung verweigern oder deutlich warnen.

**P2/P3**
- F2 · Backup (§6): rsync einer laufenden SQLite-Datei im WAL-Modus kann eine inkonsistente Kopie liefern, weil `-wal` und `-shm` nicht dabei sind. Stattdessen `sqlite3 .backup` oder `VACUUM INTO` verwenden. Die Defekt-Fotos (§4.3) liegen nicht in der DB und sind im Backup nicht erwähnt. Eine Wiederherstellung wurde nicht getestet. Weil Datenverlust möglich ist, ist die Behebung eine Bedingung (beide Punkte), kein Optionalposten.
- F3 · Überschneidungsschutz (§6): Djangos `atomic()` startet standardmäßig mit `BEGIN` (deferred), nicht mit `BEGIN IMMEDIATE`. Bei Lesen-dann-Schreiben kann der zweite Schreiber sofort mit „database is locked" scheitern, statt zu warten. In Django gibt es das erst seit 5.1 als Option `transaction_mode: IMMEDIATE`. Per Test mit parallelen Buchungen absichern. SQLite hat keine Exclusion-Constraints, der Schutz hängt also allein an dieser Transaktion.
- F4 · Fachlich offen: Das Konzept legt nicht fest, was „Mitnehmen" bei einem Gerät mit fremder Reservierung in den nächsten Stunden tut, und ob es eine Reservierung voraussetzt. Gleiches gilt für überfällige Rückgaben. Der Status „ausgegeben" verfällt sonst, wenn niemand scannt. Zwei von sieben Befragten nahmen Geräte schon bisher ohne Eintrag mit. Es braucht eine Rückgabe-Erinnerung und einen Soll-Ist-Abgleich (z. B. quartalsweise Stichprobeninventur), sonst ist das Ziel „>90 % ohne Rückfrage auffindbar" nicht zu halten.
- F5 · Rückfallebene (§4.5, §6): Das Wochen-PDF vom Freitag ist am Donnerstag bis zu 6 Tage alt. In einem Ausfall fehlen alle Reservierungen der laufenden Woche, und die Papierliste startet mit Doppelbuchungsrisiko. Der Ausfall von einem Tag ist mit den Teamleitungen abgestimmt. Für einen Ausfall über einen Tag gibt es keinen Plan. Ein tägliches Kurz-PDF ist billig.
- F6 · Plan (§8, §7): Der 24-Monate-Anonymisierungsjob ist in keinem der 12-Personentage-Pakete enthalten. Ebenso fehlen Aufbewahrungsregeln für das Änderungsprotokoll, das ebenfalls Personenbezug hat, sowie Test- und Abnahmezeit. Die Schätzung ist knapp, vor allem „gleichwertiges Gerät vorschlagen", das ein Kategorienmodell voraussetzt.

## Experiments

Bei F1 bis F3 ist die Wirkung mechanisch klar. Zwei Prüfungen lohnen sich:
- Parallelbuchungstest (F3): 20 gleichzeitige Reservierungen desselben Geräts gegen die echte Konfiguration. Bestanden: genau eine gelingt, kein 500er. Aufwand ca. 0,5 PT.
- Restore-Test (F2): Backup erzeugen, auf einer Testinstanz wiederherstellen, Integritätscheck. Aufwand ca. 0,25 PT.

## Keep

- SQLite im WAL-Modus bleibt: etwa 40 Schreibvorgänge in der Spitze (ADR Kontext) liegen weit unter dem, was SQLite verkraftet, und eine VM mit gleichem Stack läuft seit 2022 störungsfrei. Das ist belegt und passt zur 20-%-Betreuung.
- Verzicht auf Freigaben: Die Auswertung zeigt Umgehung wegen der Laserscanner-Freigabe, und die Folgerung „Sichtbarkeit statt Kontrolle" stützt das. Nicht wieder einführen.
- OIDC statt eigener Passwörter, und der enge Scope (keine Kostenverrechnung, keine ERP-Anbindung, keine App) passen zu 12 PT.
- Die SaaS-Abwägung (§9) ist nachvollziehbar gerechnet.

## Open questions

- **Erreichbarkeit von der Baustelle:** Das Konzept sagt nichts dazu, ob `intra01` über Mobilfunk erreichbar ist oder VPN nötig ist. Der Hauptnutzen (QR-Scan und „wer hat das Gerät" von der Baustelle aus, 5 von 7 Interviews) hängt davon ab. Bitte vor dem Start klären.
- **Fehlende Quellen:** Folgende Zahlen im Konzept stehen nicht in der Auswertung: Spitze von 14 Ausleihen am Montagvormittag, 3.200 € Kosten, 3 h/Woche Listenpflege. Auch „meistgenannter Grund" für die Umgehung beruht auf 2 von 7 Interviews. Bitte Quellen nachreichen.
- **Messung der Ziele:** Es gibt keine Baseline für „Wo ist Gerät X ohne Rückfrage > 90 %". Wie wird das gemessen?
- **Zuständigkeit bei Abwesenheit:** Wer betreut Software, Deployment und Backups bei Urlaub oder Ausfall des einen Entwicklers?
- **Qualifikation:** Dürfen alle 42 Mitarbeitenden alle Geräte (inkl. Laserscanner) ohne Einweisung mitnehmen? Das Konzept sagt ja, ohne Begründung außerhalb der Bürokratiefrage.