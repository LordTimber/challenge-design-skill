**Urteil: PASS WITH CONDITIONS (bestanden mit Auflagen)**

Das Konzept ist schlank und in den meisten Punkten gut begründet. Die API-Übersicht enthält aber eine Lücke, durch die ein Linkinhaber seinen Zugang selbst und beliebig oft verlängern kann, auch nachdem er abgelaufen ist. Das ist mit wenig Aufwand an einem einzigen Endpunkt zu beheben. Sie können Anfang Januar loslegen, wenn F1 vorher in der Spezifikation korrigiert ist und die Punkte 2 und 3 unten geklärt sind. Eine zweite Prüfung braucht es dafür nicht.

## Befunde

**F1 · P1 · Sicherheit, Konfidenz hoch: Der Linkinhaber kann sich unbegrenzt selbst verlängern, auch mit einem abgelaufenen Link**
- Belege:
  - Konzept 4.5 sagt: Die Objektbetreuung „gibt die Anfrage frei oder lehnt sie ab“. Die Rollenmatrix sagt zum Linkinhaber: „nein (nur anfragen)“.
  - Der Endpunkt `POST /z/{token}/verlaengern` dagegen „setzt `gueltig_bis` auf den angefragten Zeitpunkt (höchstens 8 h nach der Anfrage)“. Er prüft nur „Token gültig“.
  - „Token gültig“ ist definiert als: Token existiert und Status `aktiv`. Das Zeitfenster „wird je Endpunkt gesondert geprüft“, beim Verlängern aber nicht.
  - Die Obergrenze von 3 Tagen steht nur bei `PATCH` und beim Anlegen.
- Folgen:
  - Solange der Auftrag im ERP offen ist, kann jeder, der den Link hat, wiederkommen. Das betrifft auch einen weitergeleiteten oder alten Link. Er ruft einfach „verlaengern“ auf und öffnet dann die Türen, auch Wohnungstüren, alle 8 Stunden erneut.
  - Die Objektbetreuung bekommt nur eine E-Mail, kann aber nichts mehr verhindern. Der Freigabe-Endpunkt ist damit wirkungslos.
  - Gastlinks laufen über dieselbe Link-Seite. Ein Gast könnte so über das vom Mieter gesetzte Zeitfenster und die 7 Tage hinaus verlängern.
- Was zu tun ist:
  - `verlaengern` legt nur eine offene Anfrage an. `gueltig_bis` ändert sich erst mit `…/verlaengerung/freigeben`.
  - Anfragen sind nur bei Handwerkerzugängen erlaubt.
  - Die Obergrenze wird auch bei der Freigabe geprüft.
  - Ein Test bestätigt, dass ein abgelaufener Zugang weder öffnen noch sich selbst verlängern kann.

**Kleinere Punkte (P2/P3)**
- **P2, Widerspruch bei der Gastdauer:** Konzept 3 und `POST /portal/gastzugaenge` nennen „höchstens 7 Tage“. In der Parametertabelle steht „Gastzugang, maximale Dauer | 14 Tage“. Entscheiden Sie sich für einen Wert und tragen Sie ihn überall ein.
- **P2, Mieter wird bei Verlängerung nicht informiert:** Konzept 4.5 sagt „bei Wohnungstüren wird der Mieter informiert“. Der Freigabe-Endpunkt sieht das nicht vor, dort steht nur „Firmen-Login; Rolle laut Matrix“. Ergänzen Sie das.
- **P2, Link-Seite zeigt nach Ablauf noch Daten:** `GET /z/{token}` prüft nur „Token gültig“, nicht das Zeitfenster. Ein alter oder weitergeleiteter Link zeigt deshalb noch Adresse und Türen. Nach Ablauf sollte nur ein Hinweis „abgelaufen“ erscheinen.
- **P2, unklare Obergrenze bei Verlängerungen:** Es ist offen, ob freigegebene Verlängerungen über die 3 Tage hinausgehen dürfen. Bei `PATCH` steht „insgesamt höchstens 3 Tage“, bei der Freigabe steht keine Grenze. Legen Sie das fest.
- **P3, SMS-Erinnerung kommt zu früh:** Die SMS geht „24 h vor `gueltig_bis`“ raus. Das typische Fenster ist aber „Termin ± 1 Stunde“. Bei kurzen Zugängen käme die Erinnerung also vor dem Link oder gleichzeitig mit ihm. Senden Sie sie nur bei Zugängen, die länger als etwa 24 Stunden laufen, oder kürzer vor Ablauf.

## Experimente
- **Annahme:** Ein großer Teil der rund 1.900 Schlüsselausgaben im Jahr fällt künftig weg.
  - **Vorgehen:** Die Ausgaben von 2025 danach aufschlüsseln, welche Tür gebraucht wurde: Gemeinschafts- und Technikräume, elektronische Wohnungstür (212 Einheiten) oder mechanische Wohnungstür (400 Einheiten).
  - **Schwelle:** Mindestens etwa die Hälfte sollte über Links abgedeckt sein. Sonst die erwartete Ersparnis korrigieren.
  - **Aufwand:** etwa ein halber Tag Auswertung.

## Was so bleiben sollte
- **Öffnen nur per POST nach Klick (4.4):** Das verhindert, dass Link-Vorschauen in Messengern eine Tür auslösen.
- **Wohnungstür nur mit dokumentierter Zustimmung des Mieters (4.1), E-Mail an den Mieter bei jeder Öffnung:** Die Prüfung sitzt schon beim Anlegen und zusätzlich im Endpunkt.
- **Keine Konten, stattdessen 128-Bit-Token, an Türen und Zeitfenster gebunden und sofort sperrbar:** Bei rund 140 Betrieben, viele davon Ein-Mann-Firmen, ist das gut begründet. Weitergeben ließe sich ein Zugang auch mit Konten. Voraussetzung ist, dass F1 behoben ist.
- **Ein Server ohne Hochverfügbarkeit:** Ein Ausfall sperrt niemanden aus. Die Transponder arbeiten lokal, die Feuerwehrschlüsseldepots sind unabhängig, und der Hausmeister springt wie heute ein. Eine Hochverfügbarkeit würde die Betriebskosten etwa verdreifachen, das wäre unverhältnismäßig.
- **Token in den Logs nur mit 6 Zeichen, API-Schlüssel im Secret-Store:** So lassen sich aus Protokollen keine gültigen Links rekonstruieren.

## Offene Fragen
- Bei Wohnungen ohne elektronischen Zylinder (400 von 612): Gibt es für Handwerker weiterhin die physische Schlüsselausgabe? Wie läuft ein Auftrag, der Haustür per Link und Wohnung per Schlüssel braucht?
- Soll ein Mieter einen Handwerkerzugang zu seiner eigenen Wohnungstür sperren oder seine Zustimmung widerrufen können? Laut Matrix kann er heute nur eigene Gastzugänge sperren.
- Läuft das Öffnen über eine Cloud-API des Herstellers? Wenn ja: Was zeigt die Link-Seite, wenn diese API ausfällt, das Gateway selbst aber erreichbar ist? Der Hinweis mit der Telefonnummer des Hausmeisters ist bisher nur für ein „nicht erreichbares Gateway“ beschrieben.
- Wie lange bleiben Aufträge im ERP typischerweise offen, etwa bis zur Rechnung? Davon hängt ab, wie lange ein abgelaufener Zugang bis zur Behebung von F1 den Status `aktiv` behält.