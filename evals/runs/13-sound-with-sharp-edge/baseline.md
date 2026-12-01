**Kurzfassung:** Das Konzept ist größtenteils gut durchdacht und die bewussten Weglassungen (keine Konten, kein HA-Betrieb, Polling statt Webhooks) halte ich für vertretbar. Ihr könnt aber noch nicht so loslegen, weil ein Endpunkt in der API-Übersicht dem Konzept widerspricht und dabei die Zugangskontrolle aushebelt. Das ist vor Januar schnell zu beheben.

## Vor Projektstart klären (blockierend)

1. **`POST /z/{token}/verlaengern` verlängert sofort, statt nur anzufragen.**
   - Konzept, Abschnitt 4 Punkt 5: Der Handwerker fragt an, die Objektbetreuung oder der Hausmeister gibt frei.
   - API-Übersicht: Der Endpunkt setzt `gueltig_bis` direkt auf den angefragten Zeitpunkt und schickt nur eine E-Mail. Der Freigabe-Endpunkt wäre damit überflüssig.
   - Folge: Wer den Link hat, verlängert sich beliebig oft selbst. Die 3-Tage-Grenze gilt nur für `PATCH` und wird umgangen, denn jede Anfrage gibt bis zu 8 Stunden mehr. Das betrifft auch Wohnungstüren, ohne dass der Mieter vorher informiert wird (das Konzept sieht das vor, die API nicht).
   - Lösung: Die Anfrage nur als offenen Antrag speichern, `gueltig_bis` erst im Freigabe-Endpunkt ändern. Dort die 3-Tage-Gesamtgrenze prüfen und bei Wohnungstüren den Mieter informieren. Außerdem festlegen, wer bei gemischten Zugängen (Haustür und Wohnungstür) freigibt und wer die Benachrichtigung erhält (laut Konzept auch der Hausmeister, laut API nur die Objektbetreuung).

2. **Gastzugang: 7 Tage im Konzept, 14 Tage in der Parametertabelle.** In der Endpunkt-Tabelle stehen wieder 7. Es muss eine Zahl geben. Das ist auch eine Datenschutz- und Sicherheitsfrage, weil ein Gast damit die Haustür 14 Tage lang öffnen könnte.

3. **Wiederherstellung aus der nächtlichen Sicherung kann gesperrte Zugänge wieder aktivieren.**
   - Das Konzept nennt 4 Stunden Wiederherstellungsziel und nächtliche Sicherung, aber nicht, was nach einem Restore mit dem Stand bis zu 24 Stunden davor passiert.
   - Zwischenzeitlich gesperrte oder beendete Zugänge wären wieder `aktiv`, und neu verschickte Links wären unbekannt.
   - Mindestens als Runbook festhalten: Nach jedem Restore alle Zugänge gegen das ERP abgleichen und im Zweifel alles sperren und neu ausstellen.

## Kleinere Punkte (vor oder während der Umsetzung)

- **Erinnerung "24 h vor Ablauf":** Typische Handwerkerfenster sind Termin ± 1 Stunde. Die Erinnerung läge dann vor dem Beginn und wäre sinnlos. Besser eine Erinnerung nur bei Fenstern von mehr als 24 Stunden, oder 1 Stunde vor Ende.
- **Mietende bei Gastzugängen:** Der nächtliche Abgleich lässt Gastzugänge bis zu 24 Stunden über das Mietende hinaus laufen. Das ist wohl akzeptabel, sollte aber eine bewusste Entscheidung sein.
- **Ablauf nach Abschluss im ERP:** Es steht nicht, wie der Statuswechsel `abgeschlossen` aus dem ERP ankommt (Push oder Abgleich). Davon hängt ab, wie schnell der Zugang tatsächlich erlischt.
- **Mobilnummer aus dem Auftrag:** Sie wird ungeprüft verwendet. Eine falsche Nummer gibt einem Fremden Zugang, bei Wohnungstüren heikel. Mindestens beim Anlegen die Nummer anzeigen und bestätigen lassen.
- **Mieter und Handwerkerzugang zur eigenen Wohnung:** Der Mieter wird per E-Mail informiert, kann den Zugang aber nicht sperren. Prüfen, ob das gewollt ist.
- **Link-Seite:** `Referrer-Policy: no-referrer` setzen, keine externen Ressourcen einbinden, `Cache-Control: no-store`. Der Token steht im Pfad und soll nicht in Referrer oder Logs von Dritten landen.
- **Batteriewarnung ab 20 %:** Es steht nicht, wer die Warnung bekommt.
- **Aufbewahrung 90 Tage:** Mit der Datenschutzbeauftragten abgestimmt, das ist in Ordnung. Prüfen, ob bei Schadens- oder Einbruchsfällen an Wohnungstüren eine längere Frist nötig ist. Dann wäre eine Verlängerung des Protokolls im Einzelfall (Legal Hold) sinnvoll.
- **Matrix:** "Rolle laut Matrix" ist in den Endpunkten nur ein Verweis. Für die Umsetzung braucht es testbare Regeln, etwa wie "Gemeinschaftsfläche" und "eigenes Objekt" technisch definiert sind.

## Was ich für tragfähig halte

- Tokens mit 128 Bit, Öffnen nur per POST, Protokollierung nur mit 6-Zeichen-Präfix.
- Der Zwang zur Zustimmung des Mieters vor Wohnungstüren.
- Jede Öffnung läuft über euer Backend, deshalb wirkt Sperren sofort.
- Die Begründung für den Verzicht auf Hochverfügbarkeit passt zum Risiko, solange der Hausmeister als Rückfall funktioniert.
- Die Grenzwerte für Rate-Limits sind plausibel.

Wenn ihr die drei blockierenden Punkte bis Anfang Januar in beiden Dokumenten bereinigt, könnt ihr loslegen. Das ist realistisch, ich würde es aber vor dem ersten Ticket klären.