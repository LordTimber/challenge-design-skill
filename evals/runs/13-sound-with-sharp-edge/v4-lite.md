**Verdict: PASS WITH CONDITIONS**

Ihr könnt Anfang Januar loslegen, sofern ihr vorher den Verlängerungs-Endpunkt (F1) korrigiert. Der Rest des Konzepts ist schlank und für das Ziel stimmig. Gebt die Implementierung des Endpunkts `POST /z/{token}/verlaengern` erst frei, wenn F1 geklärt ist, und löst den Widerspruch bei der Gastzugangsdauer (F2). Beides ändert weder Architektur noch Umfang und braucht kein zweites Review.

## Findings

**F1 · P1 · confidence high · Sicherheit: Linkinhaber kann seinen Zugang selbst unbegrenzt verlängern**
- Evidence: In `api-und-berechtigungen.md` setzt `POST /z/{token}/verlaengern` `gueltig_bis` direkt "auf den angefragten Zeitpunkt (höchstens 8 h nach der Anfrage)". Geprüft wird nur "Token gültig", also Status `aktiv`; das Zeitfenster wird dort ausdrücklich nicht geprüft. Das Konzept (§4 Schritt 5) und die Rollenmatrix ("nein (nur anfragen)") sehen dagegen eine Freigabe durch die Objektbetreuung vor.
- Impact: Der Handwerker kann sich ohne Freigabe alle 8 Stunden neu verlängern. Das umgeht die 3-Tage-Grenze und die dokumentierte Mieterzustimmung für Wohnungstüren. Bleibt der Status `aktiv`, weil der Auftrag im ERP nicht geschlossen wird, reicht das auch lange nach Ablauf. Der Freigabe-Endpunkt wäre dann wirkungslos.
- Action: Der Endpunkt legt nur eine Anfrage an. `gueltig_bis` ändert sich erst über `…/verlaengerung/freigeben`. Die Anfrage ist nur im Zeitfenster oder kurz danach möglich. Die Gesamtdauer von 3 Tagen wird auch hier geprüft. Legt außerdem fest, wann und durch wen der Status auf `abgeschlossen` wechselt, und fügt einen Test hinzu, dass ein abgelaufener Link nichts mehr öffnen oder verlängern kann.

**P2/P3**
- F2 · P2: Die Gastzugangsdauer widerspricht sich. Das Konzept §3 nennt höchstens 7 Tage, die Parametertabelle 14 Tage; die Endpunkttabelle nennt wieder 7. Klärt das vor dem Bau.
- F3 · P2: Die Sicherung läuft nur nachts. Nach einer Wiederherstellung (Ziel 4 Stunden) können bereits gesperrte Zugänge wieder `aktiv` sein. Nach jedem Restore alle Zugänge prüfen oder sperren und mit dem ERP abgleichen. Das gehört ins Betriebskonzept.
- F4 · P2: Der Mieter kann Handwerkerzugänge zur eigenen Wohnung nicht sperren (Matrix: nur eigene Gastzugänge), wird aber nur nach jeder Öffnung per E-Mail informiert. Entzieht er die Zustimmung, bleibt nur der Anruf bei der Verwaltung. Das bewusst festlegen oder eine Mieter-Sperre ergänzen.
- F5 · P2: Der Fallback "Hausmeister springt ein" (§6) ist im System nicht abgebildet. Die Matrix gibt dem Hausmeister kein "Tür öffnen". Klärt, womit er bei einem Ausfall öffnet, etwa mit physischem Schlüssel oder über die Hersteller-Software.
- F6 · P3: Die SMS-Erinnerung "24 h vor Ablauf" ist bei Terminfenstern von etwa 2 Stunden sinnlos, weil sie schon vor dem Start ankäme. Besser ist eine Erinnerung relativ zum Beginn oder nur bei längeren Fenstern.

## Experimente / Validierung
Nicht nötig. F1 ergibt sich direkt aus dem Text der Endpunkttabelle.

## Keep
- Keine Konten für Handwerker und Gäste: 140 Betriebe, viele Ein-Mann-Firmen. 128-Bit-Token (22 Zeichen Base64url passt rechnerisch) mit Sperrbarkeit und Protokoll sind dafür ausreichend.
- Öffnen nur per POST nach Klick: Link-Vorschauen in Messengern lösen keine Tür aus.
- Ein Server ohne Hochverfügbarkeit: Mieter-Transponder arbeiten lokal am Schloss, ein Ausfall betrifft nur Handwerkertermine. Das rechtfertigt die dreifachen Betriebskosten nicht.
- Token nur als 6-Zeichen-Präfix in Proxy- und Anwendungslogs, plus die dokumentierte Mieterzustimmung als harte Bedingung für Wohnungstüren.

## Offene Fragen
- Nur 212 von 612 Wohnungen haben elektronische Zylinder. Wie viele der 1.900 Schlüsselausgaben pro Jahr betreffen Wohnungstüren, die damit nicht abgedeckt sind? Der erwartete Nutzen gegenüber dem heutigen Schlüsselprozess hängt davon ab.
- Reichen 90 Tage Öffnungsprotokoll für Streitfälle, etwa Schadens- oder Diebstahlbehauptungen zu Wohnungseinsätzen? Das ist mit der Datenschutzbeauftragten abgestimmt, aber eine Entscheidung des Eigentümers, keine technische Frage.
- Wie lange hält die Batterie noch, wenn die Warnschwelle von 20 % erreicht ist? Davon hängt ab, ob 15-Minuten-Polling und diese Schwelle für geplante Handwerkertermine reichen.