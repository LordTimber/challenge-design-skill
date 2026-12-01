# ADR-001: SQLite statt PostgreSQL für das Gerätebuch

Status: angenommen · 11.11.2026

## Kontext

- 42 Mitarbeitende haben Zugang, etwa 30 nutzen das Tool regelmäßig.
- Schreiblast: 1.140 Ausleihen pro Jahr; mit Reservierung, Ausgabe und Rückgabe rund 3.500 Schreibvorgänge im Jahr, in der Spitze etwa 40 an einem Vormittag.
- Lesezugriffe: geschätzt einige hundert pro Tag.
- Betrieb: eine VM, betreut von einer Person mit 20-%-Stelle. Urlaubsplaner und Zeiterfassungs-Export laufen dort seit 2022 mit Django und SQLite, bisher ohne datenbankbezogene Störung.

## Entscheidung

SQLite im WAL-Modus, eine Datei auf der lokalen SSD von `intra01`.

## Begründung

- Die Last liegt um Größenordnungen unter dem, was SQLite bewältigt.
- Kein zusätzlicher Datenbankdienst, der gepatcht, überwacht und gesichert werden muss.
- Gleicher Betriebsablauf wie bei den beiden bestehenden Tools.
- Django abstrahiert die Datenbank. Ein späterer Umzug auf PostgreSQL ist per Export/Import in etwa einem Personentag machbar.

## Konsequenzen

- Nur ein Anwendungsserver, kein horizontales Skalieren – akzeptiert.
- Schreibtransaktionen werden serialisiert; bei dieser Last ohne spürbare Wartezeit.
- Auslöser für einen Wechsel: Bedarf an einem zweiten Anwendungsserver oder Sperrwartezeiten über 1 s im Log.
