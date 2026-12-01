# Gerätebuch: Kritik an Konzept, ADR und Ist-Auswertung

Ich habe alle drei Dokumente gelesen. Die Punkte stehen nach Schwere sortiert. Die ersten vier sollten vor dem Start geklärt sein.

## Blocker vor dem Start

**1. Die Kalibrierlogik behebt die Ursache der vier Überschreitungen nicht.**
- Laut Auswertung sind alle vier Fristüberschreitungen gleich entstanden. Die Frist fiel zu spät auf, und das externe Labor braucht inklusive Versand drei bis vier Wochen.
- Das Konzept warnt aber nur 14 Tage vorher (Abschnitt 4.4). Das ist kürzer als die Laufzeit des Labors. Jedes Gerät würde mit Ansage zu spät eingeschickt.
- Die Reservierungssperre greift erst, wenn das Reservierungsende hinter dem Fälligkeitsdatum liegt. Sie müsste aber schon ab Fälligkeit minus Laborlaufzeit gelten, sonst ist das Gerät genau dann verliehen, wenn es im Labor sein müsste.
- Das Ziel „0 Einsätze mit abgelaufener Kalibrierung" ist mit dieser Logik nicht erreichbar.
- Korrektur: Vorlauf von mindestens 6 Wochen und ein Feld „Laborvorlauf" pro Gerät. Die Sperre gilt ab Fälligkeit minus Vorlauf, und die Mail eskaliert, wenn niemand reagiert.

**2. Es gibt Lücken, durch die ein Gerät mit abgelaufener Kalibrierung trotzdem hinausgeht.**
- Die Sperre greift nur bei Reservierungen. Ein „Mitnehmen" per QR ohne Reservierung oder eine Verlängerung einer laufenden Ausleihe wird nirgends geprüft. Verlängerung und Ausleihe ohne Reservierung sind im Konzept gar nicht beschrieben.
- Es gibt nur ein Feld „nächste Fälligkeit". Zertifikate und eine Kalibrierhistorie fehlen.
- Bei einem Kundenstreit wie den 3.200 € muss man aber belegen können, dass das Gerät zum Messzeitpunkt gültig kalibriert war.
- Das Fälligkeitsdatum wird von Hand gepflegt. Vergisst der Gerätewart es nach der Kalibrierung, ist die ganze Überwachung wertlos. Ein Intervall pro Gerät, aus dem sich das Datum berechnet, wäre robuster.

**3. Das Backup kann eine unbrauchbare Kopie liefern.**
- `rsync` auf die laufende `geraetebuch.sqlite3` im WAL-Modus ist nicht konsistent. Committete Daten stehen teilweise nur in der `-wal`-Datei, und die Hauptdatei kann mitten im Schreiben kopiert werden.
- Das Konzept nennt kein `sqlite3 .backup` oder `VACUUM INTO`.
- Fotos der Defektmeldungen liegen vermutlich im Medienordner. Dieser steht nicht im Backup.
- Ein Restore-Test fehlt.
- Das Backup ist also so, wie es beschrieben ist, nicht zuverlässig. Das kostet einen halben Tag zu beheben, ist aber ein Muss.

**4. Der Zugriff von der Baustelle ist ungeklärt.**
- Der meistgenannte Wunsch (5 von 7) ist, von der Baustelle aus zu sehen, wer das Gerät hat. Gleichzeitig läuft die Anwendung auf einer internen Intranet-VM mit OIDC.
- Das Konzept sagt nicht, ob das Diensthandy ohne VPN dort hinkommt. QR-Scan und Rückgabe funktionieren sonst im Feld nicht.
- Ohne Zugang gibt es keine Einträge, und die Zielgröße „Geräte schneller finden" ist tot.
- Das ist eine Architekturfrage und gehört vor die Umsetzung.

## Schwere Mängel

**5. Der Aufwand ist zu knapp geschätzt, und es fehlen Posten.**
- In den 12 Personentagen fehlen:
  - der Import des nächtlichen Projektnummer-CSV samt Validierung
  - der Anonymisierungsjob nach 24 Monaten
  - die Foto-Ablage
  - das Modell für „gleichwertiges Gerät"
  - Mobile-Tests, Deployment, Dokumentation und Puffer
- „Kalibrierung, Sammelmail, Wochen-PDF" mit 2 Tagen und „Rechte, Protokoll, OIDC" mit 1 Tag sind sehr optimistisch.
- Das Gesamtbild ist: ein Entwickler, 20 % Stelle, null Puffer, und dieselbe Person betreibt auch Urlaubsplaner und Zeiterfassungs-Export.
- Die „rund drei Monate" gelten nur, wenn nichts dazwischenkommt. Realistisch ist eher das Doppelte.

**6. Es gibt keine Vertretung für den Entwickler.**
- Die Auswertung zeigt, dass der Gerätewart eine Vertretungsregel will. Der Betrieb des Systems hängt aber an einer einzigen Person mit 20 % Zeit.
- Nach dem Go-live ist das Konzept für Wartung und Weiterentwicklung im Ausfall schlicht blank.

**7. Stille Ausfälle der kritischen Jobs werden nicht überwacht.**
- Das Monitoring prüft nur, ob die URL erreichbar ist. Ein gescheiterter 07:00-Job oder ein gescheitertes Backup fällt nicht auf.
- Die Sammelmail ist die einzige Kalibrierüberwachung. Dasselbe Prinzip „fällt erst kurz vorher auf" würde wieder zuschlagen.
- Zusätzlich schickt die tägliche Mail 14 Tage lang dieselbe Liste. Das führt zu Abstumpfung, und niemand quittiert.

**8. Die Rückfallebene ist schwächer als dargestellt.**
- Das Wochen-PDF ist bei einem Ausfall bis zu sieben Tage alt. Reservierungen und Ausgaben seit Freitag fehlen.
- „Der Gerätewart trägt danach nach" bedeutet Papierliste plus Nacherfassung. Das ist genau das Muster, in dem Geräte „kurz mal" ohne Eintrag verschwinden.
- Die Abstimmung mit den Teamleitungen deckt einen Ausfall von einem Arbeitstag ab, nicht eine Woche.

**9. Die Erfolgsmessung ist wacklig.**
- Die Basis „23 Konflikte" stammt aus den Störungsnotizen des Gerätewarts. Sie ist laut den Interviews unterzählt, weil Geräte ohne Eintrag mitgenommen wurden.
- Ein besseres System macht Konflikte sichtbarer. Die Zahl kann nach Einführung also steigen, obwohl alles besser läuft.
- „Doppelt verplant" und „nicht auffindbar" haben verschiedene Ursachen und stehen in einer Zielgröße.
- „> 90 % ohne Rückfrage" und „0 abgelaufene" haben keine Messmethode und keine Baseline.
- Die Daten sind von 2025. Im Oktober 2026 liegen fast zwölf Monate neuere Zahlen vor.

**10. Einführung und Übergang sind dünn.**
- Der Pilot läuft nur mit der Vermessung. Geräte werden aber abteilungsübergreifend genutzt (Bauphysik, Akustik).
- Es steht nirgends, wie lange Excel und Whiteboard parallel laufen und wann sie abgeschaltet werden. In dieser Zeit gibt es zwei Wahrheiten.
- Die Leitung Akustik hat laut Kopfzeile nicht zugestimmt, obwohl Schallpegelmessgeräte im Bestand sind und Akustik in den Interviews vertreten war.
- Der Bestand umfasst „Zubehörteile". Das Datenmodell sagt nicht, ob Sets (Tachymeter, Stativ, Prisma) als ein oder mehrere Posten ausgeliehen werden.
- Die Aufkleber auf 64 Geräten (Baustelle, Wetter, Laptops) bekommen einen Personentag samt Einführung.

## Mittlere Punkte

**11. Die Anwendung setzt `BEGIN IMMEDIATE` nicht von selbst.**
- Django startet Transaktionen standardmäßig ohne `IMMEDIATE`. Je nach Version ist dafür die Option `transaction_mode` oder eigener Code nötig.
- Bei einem Lese-dann-Schreib-Lauf in einer aufgeschobenen Transaktion droht „database is locked", und zwar genau bei der Überschneidungsprüfung. Das gehört in einen Test, nicht in die Hoffnung.
- Auch der Timeout ist nirgends festgelegt.

**12. Die ADR ist im Kern vertretbar, aber unvollständig.**
- Die Last passt klar zu SQLite. Die Entscheidung selbst würde ich nicht anfassen.
- Der Wechselauslöser „Sperrwartezeiten über 1 s im Log" ist so nicht erfüllbar. SQLite protokolliert solche Wartezeiten nicht von selbst, man müsste sie erst messen.
- Die Aussage „PostgreSQL-Umzug in einem Personentag" ist unbelegt.
- Die Backup-Konsequenzen (Punkt 3) fehlen.

**13. Der Datenschutz hat offene Enden.**
- Nach 24 Monaten wird der Personenbezug aus der Historie entfernt. Die Aufbewahrung des Änderungsprotokolls („wer, wann, was") ist aber nicht geregelt.
- Das Protokoll enthält ebenfalls Namen. Die Fotos der Defektmeldungen sind nicht geklärt, auch bei Personen im Bild.
- Wer ein Gerät hat, ist für alle sichtbar. Das ist gewollt, sollte aber ausdrücklich als Zweck festgehalten werden, wenn „Auswertungen pro Person gibt es nicht" gelten soll.

**14. Der Alternativenvergleich ist einseitig.**
- Das SaaS-Angebot (rund 3.000 € im Jahr) wird gegen Eigenentwicklung ohne Kosten für 12 Personentage plus laufenden Betrieb gestellt. Die Nutzerzahl 42 ist außerdem höher als die etwa 30 regelmäßigen.
- Fertige Open-Source-Systeme für Asset-Verwaltung mit QR-Codes (zum Beispiel Snipe-IT) werden nicht betrachtet. Ich habe nicht geprüft, ob deren Reservierungsfunktion reicht.

**15. Die Interpretation der Auswertung ist dünner als der Schluss.**
- „Nicht fehlende Kontrolle" folgt aus sieben Kurzinterviews. Zwei davon sagen offen, sie hätten ohne Eintrag mitgenommen, und das ist sehr wohl ein Kontrollproblem.
- Das Konzept löst es mit „kein Freigabeprozess". Das ist plausibel, aber nichts im System sorgt dafür, dass der Scan tatsächlich passiert.

## Was tragfähig ist

- Das Prinzip ohne Freigabeschleife.
- SQLite bei dieser Last.
- Die Beschränkung auf einen MVP.

## Empfehlung

Starten kann ihr nächste Woche. Vorher müssen aber Kalibrierlogik (Punkte 1 und 2), Backup (3) und Zugang von der Baustelle (4) geklärt und im Konzept geändert sein. Den Aufwand sollte jemand neu schätzen, der die Posten aus Punkt 5 aufnimmt.