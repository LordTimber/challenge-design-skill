**Verdict: PASS WITH CONDITIONS**

Ich habe kein P0 gefunden. Das Konzept ist insgesamt solide und angemessen dimensioniert. Zwei P1-Punkte sollten Sie aber vor dem Start im Konzept nachziehen, weil sonst das wichtigste Ziel verfehlt wird. Das ist die Kalibrierung mit „0 Einsätze mit abgelaufener Kalibrierung". Dazu kommen die Ausgabe-Regeln per QR, die nicht festgelegt sind. Beides lässt sich in wenigen Stunden Konzeptarbeit beheben. Die Umsetzung kann nächste Woche beginnen, sobald F1 und F2 eingearbeitet sind. Die Aussage gilt für die vorliegenden drei Dokumente. Dieser Review ist ein Befund, keine Freigabe.

Das Problem ist ein Verleih ohne Sichtbarkeit und ohne Fristenüberwachung: 23 Konflikte, 4 überschrittene Kalibrierfristen und eine gesperrte Excel-Datei. Zu entscheiden ist die Eigenentwicklung (12 PT, SQLite) gegenüber SaaS, Kalender oder Excel.

## Findings

**F1 · P1 · confidence high · Anforderung: Die Kalibrierlogik behebt die dokumentierte Ursache nicht**
- Evidence: Auswertung, Abschnitt „Zahlen 2025": Alle 4 Überschreitungen entstanden gleich, nämlich „Frist fiel erst kurz vorher auf, Gerät ging zu spät ins Labor". Das Labor braucht „drei bis vier Wochen" inklusive Versand. Konzept §4.4: Die Mail kommt nur 14 Tage vor Fälligkeit, und die Reservierungssperre greift erst, wenn die Reservierung nach dem Fälligkeitsdatum endet.
- Impact:
  - 14 Tage Vorlauf sind kürzer als die 21 bis 28 Tage Laborzeit. Der historische Fehler würde mit dem neuen System genauso wieder auftreten.
  - Das Ziel „0 abgelaufene Kalibrierungen" (§2) ist so konstruktionsbedingt nicht erreichbar.
  - Die Sperre erlaubt Buchungen bis zum Fälligkeitstag. Das Gerät müsste aber rund 4 Wochen vorher im Labor sein. Buchbarkeit und Laborzeit widersprechen sich.
  - Es gibt keine Bestätigung, dass ein Gerät tatsächlich versandt wurde. Es gibt auch keine Eskalation, wenn die Mail ignoriert wird. Die Vertretung bekommt nur dieselbe Mail.
- Action:
  - Vorlaufzeit auf mindestens 6 Wochen setzen, als Parameter und nicht als feste Zahl.
  - Reservierungen sperren, deren Ende nach (Fälligkeit minus Laborvorlauf) liegt.
  - Status „zur Kalibrierung beauftragt" einführen, mit Wiederholung der Mail, bis er gesetzt ist, und Eskalation an die Leitung.
  - Sofort, unabhängig vom Projekt: die 18 Fälligkeiten heute in Kalendererinnerungen des Gerätewarts und der Vertretung eintragen. Die Umsetzung dauert 3 Monate, die Lücke besteht jetzt.

**F2 · P1 · confidence medium-high · Anforderung: Der Weg „Mitnehmen" per QR umgeht die Regeln, die das Konzept verspricht**
- Evidence: Konzept §4.3 und §4.4: Überschneidungs- und Kalibriersperre sind nur für Reservierungen beschrieben. „Mitnehmen" und „Zurückgeben" haben keine Regeln. Das Konzept verzichtet bewusst auf Freigaben (§5) und stützt sich auf Interviews, nach denen Geräte „kurz mal" mitgenommen werden (Auswertung).
- Impact: Gerade das „kurz mal mitnehmen" wird zum Normalfall, und dafür fehlt die Festlegung. Folgende Fälle sind offen:
  - Ein Gerät ohne Reservierung wird mitgenommen, hat aber morgen eine fremde Reservierung. Es gibt kein Enddatum, also keine Überschneidungsprüfung.
  - Ein Gerät mit abgelaufener Kalibrierung wird mitgenommen. Die Sperre greift nur bei der Reservierung.
  - Die Rückgabe ist überfällig, und die nächste Reservierung beginnt. Das ist die Ursache für „nicht auffindbar".
  - Jemand scannt ein Gerät, das noch auf eine andere Person ausgegeben ist. Übergabe oder Fehlbuchung?
  - Zubehör und Sets: Laserscanner plus Stativ plus Laptop. Das Modell kennt nur Einzelgeräte, aber §4.2 verspricht „gleichwertiges Gerät", wofür es Gerätekategorien bräuchte.
- Action: Zustandsautomat für Gerät und Reservierung ausformulieren, mit Regeln pro Übergang und Warnung statt Blockade, wo Sie bewusst nicht bremsen wollen:
  - Mitnehmen: Pflicht-Enddatum, Standard z. B. 3 Tage (mittlere Dauer 3,1).
  - Überfällig: Status „überfällig", Hinweis an Entleiher und Gerätewart.
  - Abgelaufene Kalibrierung: Ausgabe sperren, keine bloße Warnung.
  - Übergabe zwischen Personen: eigener, protokollierter Vorgang.
  - Sets: Zubehör als Kinder-Inventarnummern oder Gerätegruppe festlegen.
- Validate: Zehn reale Ausleihfälle aus der Excel-Liste 2025 als Testskript durch den Ablauf spielen. Der Gerätewart sollte dabei jeden Fall ohne Rückfrage entscheiden können.

**P2/P3** (die wertvollsten fünf):
- **P2 · Backup unzureichend:** §6 kopiert per rsync nur die Datei `geraetebuch.sqlite3` eines laufenden WAL-Betriebs. Die `-wal`-Datei fehlt, und der Kopierstand kann inkonsistent sein (Allgemeinwissen zu SQLite). Das Backup sollte über `sqlite3 .backup` oder `VACUUM INTO` laufen. Außerdem fehlen hochgeladene Defekt-Fotos im Backup, und ein Restore-Test steht nicht im Plan.
- **P2 · Aufwand und Kapazität:** 12 PT haben kein Testen, keinen Puffer und keine Posten für Wochen-PDF-Erzeugung, Mailjob, CSV-Import der Projektnummern und Löschjob nach 24 Monaten. Auch die Gerätekategorien aus F2 fehlen, und der Umfang wirkt knapp (meine Einschätzung: eher 18 bis 25 PT). Der „interne Entwickler (20 %)" betreibt laut ADR auch intra01 samt zwei anderer Tools. Betrieb und Support nach Go-live konkurrieren mit der Umsetzung (Bus-Faktor 1). Das ist auch die Grundlage der „1 Arbeitstag Ausfall"-Abstimmung.
- **P2 · Datenschutz:** Der Löschjob und die Pseudonymisierung stehen nicht im Aufwand. Offen ist, ob die 24-Monats-Entfernung auch das Änderungsprotokoll („wer/wann/vorher/nachher", §5) und die Fotos erfasst. Das Wochen-PDF auf dem Fileserver enthält vermutlich Namen. Rechte auf den Lager-Ordner und die Aufbewahrung dort sind nicht geregelt.
- **P2 · Erfolgsmessung:** „> 90 % ‚Wo ist Gerät X?' ohne Rückfrage" hat keine Messmethode und keine Baseline. Der Pilot hat keine Abbruch- oder Go-Kriterien. Unklar ist auch, ob im Pilot alle 64 Geräte erfasst sind, obwohl nur Vermessung bucht. Dann laufen die Geräte der Bauphysik am System vorbei und die Daten sind falsch.
- **P2 · Begründung der Freigabe-Streichung überhöht:** §5 nennt die Freigabe „den meistgenannten Grund" für Mitnahmen an der Liste vorbei. Die Auswertung belegt dafür 2 von 7 Befragten. Die Freigabe betraf nur die Laserscanner. Alle Geräte freizugeben ist eine Entscheidung, die über den Beleg hinausgeht. Ein bloßer Hinweis oder eine Benachrichtigung bei den zwei Scannern wäre milder.
- **P3 · SQLite im Detail:** `BEGIN IMMEDIATE` ist in Django nicht der Standard, denn `atomic()` startet deferred. Es braucht `transaction_mode: IMMEDIATE` (ab Django 5.1, Allgemeinwissen) oder eine Entsprechung, plus einen Parallelitätstest. Der ADR-Auslöser „Sperrwartezeiten über 1 s im Log" ist nicht beobachtbar, weil Django solche Wartezeiten nicht von selbst loggt.

## Experimente

| Hypothese | Methode | Schwelle | Aufwand |
|---|---|---|---|
| Das System ist von der Baustelle per Handy erreichbar (nicht belegt) | QR-URL mit Diensthandy im Mobilfunk testen, ohne WLAN und ohne VPN | Login und Buchen in unter 30 s, sonst ist die Kernanforderung „von der Baustelle aus sehen" verfehlt | 30 Minuten |
| Nutzer scannen wirklich (Annahme der Wirksamkeit, nicht belegt) | Im Pilot wöchentlich Soll/Ist-Stichprobe von 10 Geräten im Lager | Mindestens 90 % übereinstimmend, sonst Datenqualität unzureichend | 1 h pro Woche |
| Backup ist wiederherstellbar | Restore auf Testmaschine, danach Abgleich der Zeilenzahlen | Restore fehlerfrei und vollständig | 1 Stunde |
| Jede Spitzenbuchung bleibt konsistent | Parallelbuchungstest desselben Geräts, z. B. 20 Threads | Keine Doppelbuchung, kein Lock-Fehler | 0,5 Tage |

## Keep

- **SQLite statt PostgreSQL (ADR-001).** Die Zahlen stimmen: 1.140 × 3 ≈ 3.500 Schreibvorgänge im Jahr und etwa 40 in der Spitze am Vormittag. Das ist weit unter SQLite-Grenzen, und die Konsistenz von Prüfung und Buchung in einer Transaktion ist korrekt gedacht. Gleicher Stack wie bei den anderen Tools. Der Rückweg in etwa 1 PT ist plausibel.
- **Kein ERP, keine native App, keine Wartungsplanung.** Die Interviews stützen das (niemand wünscht eine App), und es begrenzt den Umfang.
- **QR-Aufkleber plus Smartphone-Web.** Alle haben ein Diensthandy mit Kamera, das senkt die Hürde.
- **Datenschutz-Struktur.** Verzeichniseintrag, Löschfrist, keine Personenauswertungen und Information der Belegschaft sind vorhanden. Nachzuziehen ist nur das Protokoll und die Fotos (siehe oben).
- **Fallback bei Ausfall.** Ein Tag mit Papierliste ist mit den Teamleitungen abgestimmt und bei der geringen Auslastung (rechnerisch etwa 22 %: 1.140 × 3,1 Tage / (64 × rund 250 Tage)) vertretbar.

## Open questions

- Ist intra01 von der Baustelle ohne VPN erreichbar? Wenn nicht, bricht der Hauptwunsch (5 von 7 Befragten) weg.
- Ist die Auslastung auf wenige Geräte konzentriert (Scanner, Tachymeter)? Konflikte betreffen nur 2 % der Ausleihen. Der Wert des Projekts hängt dann stark an der Kalibrierung, nicht an der Buchung.
- Wie sehen Gesamtkosten gegenüber SaaS (rund 3.000 € pro Jahr) aus? Entwicklung, Betrieb und Support sind im Konzept nicht beziffert, und der Nutzen ist mit etwa 3.200 € einmalig plus 1,5 h pro Woche nur grob quantifiziert. Eine Rechnung steht aus; die Eigenentwicklung ist plausibel, aber nicht belegt.
- Wer ist die Vertretung des Entwicklers bei Ausfall?
- Was passiert, wenn der Identity-Provider ausfällt, während intra01 läuft?
- Wie schnell entstehen neue Projektnummern in der Zeiterfassung, und was geschieht bei einer Reservierung auf eine Nummer, die der nächtliche CSV-Export noch nicht enthält?