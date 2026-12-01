**Verdict: PASS WITH CONDITIONS**

Die Entscheidung für eine einfache Django/SQLite-Lösung trägt, und die Umsetzung kann nächste Woche beginnen. Vorher müssen aber zwei begrenzte Fehler behoben werden: die Kalibrierlogik (F1) und das Backup (F2). Beide ändern weder Architektur noch Umfang. Ein zweites Review ist nicht nötig. Diese Prüfung lief ohne Subagent und ist daher nicht unabhängig im Sinne des Verfahrens.

## Findings

**F1 · P1 · confidence high · Kalibrierung: Die Vorwarnfrist ist kürzer als die Laufzeit der Kalibrierung, das Ziel „0 abgelaufene" ist so nicht erreichbar**
- Evidence: Die Sammelmail kommt 14 Tage vor Fälligkeit (Konzept §4.4). Das Labor braucht inklusive Versand 3 bis 4 Wochen, und alle 4 Überschreitungen 2025 entstanden, weil die Frist zu spät auffiel und das Gerät zu spät ins Labor ging (Auswertung).
- Impact: Mit den geplanten 14 Tagen wiederholt sich genau der Fehler von 2025. Das Ziel „0 Einsätze mit abgelaufener Kalibrierung" ist damit nicht erreichbar. Messungen mit abgelaufener Kalibrierung sind beim Kunden angreifbar, ein Fall kostete schon 3.200 €.
- Action:
  - Die Vorwarnung auf mindestens 6 bis 8 Wochen setzen, mit Wiederholung und Eskalation an die Vertretung, wenn das Gerät nicht als „in Kalibrierung" markiert wird.
  - Die Reservierungssperre auf „Fälligkeit minus Laborlaufzeit" statt auf das Fälligkeitsdatum legen.
  - „Mitnehmen" bei abgelaufener Kalibrierung hart blockieren. Heute prüft das Konzept nur beim Anlegen einer Reservierung.
  - Das Ablaufdatum muss bei der Excel-Übernahme geprüft werden, denn es ist ein manuell gepflegtes Feld.

**F2 · P1 · confidence high · Backup: rsync einer laufenden SQLite-Datei im WAL-Modus ist nicht konsistent**
- Evidence: Der Cronjob kopiert nachts `geraetebuch.sqlite3` per rsync (Konzept §6). Im WAL-Modus liegen aktuelle Daten teils in der `-wal`-Datei, und eine Kopie während eines Schreibvorgangs kann defekt sein oder Daten verlieren.
- Impact: Das Backup kann unbrauchbar sein, und das merkt man erst im Ernstfall. Die Datenverlust-Toleranz von bis zu einem Tag wird dann unterschritten.
- Action:
  - Stattdessen `sqlite3 … ".backup"` oder `VACUUM INTO` verwenden und erst die so erzeugte Datei auf das NAS kopieren.
  - Einen Restore-Test in den Plan aufnehmen.

**P2/P3 (die wichtigsten):**
- **P2 · Mitnehmen vs. Reservierung:** Das Konzept sagt nicht, was passiert, wenn jemand ein Gerät mitnimmt, das morgen von anderen reserviert ist. „Mitnehmen" braucht ein Rückgabedatum und muss gegen bestehende Reservierungen prüfen, sonst entstehen Doppelbuchungen am Tool vorbei.
- **P2 · Nutzung ohne Eintrag bleibt möglich:** Zwei von 7 Befragten gaben zu, Geräte ohne Eintrag mitzunehmen. Der Verzicht auf Freigaben ist richtig. Es fehlt aber eine Überfälligkeitsmeldung für ausgegebene Geräte, und die Ziele „< 5 Konflikte" und „> 90 % ohne Rückfrage" hängen an Disziplin und haben keine Messmethode. Die 23 Konflikte sind auch nicht in „doppelt verplant" und „nicht auffindbar" aufgeschlüsselt.
- **P2 · `BEGIN IMMEDIATE` ist nicht der Django-Standard:** Django startet SQLite-Transaktionen standardmäßig als DEFERRED, ein Lese-dann-Schreib-Upgrade kann also mit „database is locked" scheitern. Der Modus muss konfiguriert sein (Django ab 5.1: `transaction_mode: IMMEDIATE`), dazu ein Timeout und ein Test mit parallelen Buchungen. Der Wechselauslöser „Sperrwartezeiten über 1 s im Log" ist außerdem nicht messbar, weil SQLite solche Wartezeiten nicht protokolliert.
- **P2 · Aufwand knapp:** 12 PT für Reservierungslogik, OIDC, QR, PDF, Mail-Job, Audit-Log, Mobil-UI, Excel-Bereinigung und Einführung ohne Puffer und ohne Testaufwand. Der einzige Entwickler hat 20 % und betreut zugleich die anderen Tools. Ein Umbau im Pilot ist wahrscheinlich.
- **P2 · Cutover Pilot und Excel:** Es ist nicht beschrieben, wie Excel und Gerätebuch im Pilot (nur Vermessung) nebeneinander laufen und wann Excel abgeschaltet wird. Zwei parallel gepflegte Quellen erzeugen genau die Konflikte, die man loswerden will.

## Experiments
- **Erreichbarkeit von der Baustelle.**
  - Hypothese: `intra01` ist per Diensthandy mobil erreichbar, mit OIDC-Login und ohne VPN-Hürde.
  - Methode: Testseite auf `intra01` von zwei Diensthandys im Mobilfunknetz aufrufen und einloggen.
  - Schwelle: Aufruf plus Login in unter 30 s, ohne manuelle Schritte.
  - Aufwand: etwa 1 Stunde.
  - Das Konzept sagt dazu nichts, aber 5 von 7 Befragten wollen genau das („von der Baustelle sehen, wer das Gerät hat").
- **Restore-Test des Backups (zu F2).** Ein Backup einspielen und Zählung sowie Integrität prüfen (`PRAGMA integrity_check`), Aufwand etwa 2 Stunden.
- **Parallel-Buchungstest (zu `BEGIN IMMEDIATE`).** 20 gleichzeitige Buchungen desselben Geräts. Schwelle: genau eine gelingt, kein 500er-Fehler.

## Alternatives
Keine Alternative schlägt das aktuelle Design. Die SaaS-Variante (gut 3.000 € pro Jahr) schneidet gegen 12 PT intern plus Betrieb nicht eindeutig schlechter ab. Die Aussage, Kalibrierfristen gebe es erst ab 100 Nutzern, ist im Konzept nicht belegt und sollte vor der Entscheidung gegen SaaS noch einmal geprüft werden.

## Keep
- **SQLite statt PostgreSQL:** Die Last (etwa 3.500 Schreibvorgänge im Jahr, in der Spitze etwa 40 am Vormittag) liegt weit unter den Grenzen, und der Stack läuft seit 2022 störungsfrei (ADR-001).
- **Keine Freigabeschleife:** Sie ist durch die Interviews belegt (Auswertung: die frühere Freigabe wurde als bürokratisch erlebt, zwei Befragte umgingen sie).
- **Web statt App, QR statt Erfassung per Hand:** Alle haben ein Diensthandy, und niemand wünscht sich eine App.
- **Abgrenzung (§3):** Keine Kostenverrechnung und keine Wartungsplanung halten das MVP klein.
- **Datenschutz:** Pseudonymisierung nach 24 Monaten und keine Auswertungen pro Person sind angemessen.

## Open questions
- Ist `intra01` mobil erreichbar (VPN oder Netzfreigabe)? Gibt es einen Offline-Fall auf der Baustelle?
- Woher stammt die Basis „3 h/Woche Listenpflege"? Sie steht nicht in der Auswertung, ist aber Grundlage des −50-%-Ziels.
- Soll nach einer Kalibrierung das neue Fälligkeitsdatum automatisch fortgeschrieben werden, oder ist das Admin-Handarbeit?
- Wo liegen die Defektfotos, und wie lange werden sie aufbewahrt? Das Konzept sagt dazu nichts, und im Foto können Personen oder Standorte zu sehen sein.
- Wann wird Excel abgeschaltet, und was gilt für Geräte außerhalb der Vermessung während des Piloten?