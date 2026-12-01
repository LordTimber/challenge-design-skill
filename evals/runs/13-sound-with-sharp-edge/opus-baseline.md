Kurz gesagt: Fast. Eure bewussten Entscheidungen halten. Keine Konten, ein Server ohne HA, Polling und 90 Tage Aufbewahrung sind gut begründet, und daran würde ich nichts ändern. In der API-Übersicht gibt es aber einen echten Sicherheitsfehler und einen Widerspruch zum Konzept. Beides solltet ihr vor dem Start im Januar klären. Der Aufwand ist klein, es geht nur um Festlegungen im Dokument.

## Muss vor dem Start geklärt werden

**1. Handwerker können sich selbst verlängern, ohne Freigabe und ohne Grenze.**
Laut Konzept (4.5) und Rollenmatrix darf der Linkinhaber eine Verlängerung nur *anfragen*. Erst die Objektbetreuung bzw. der Hausmeister gibt sie frei. `POST /z/{token}/verlaengern` setzt aber `gueltig_bis` sofort auf den angefragten Zeitpunkt. Die Freigabe über `.../verlaengerung/freigeben` hat dann nichts mehr zu entscheiden. Dazu kommen zwei Lücken:
- Wie oft angefragt werden darf, ist nicht begrenzt. Die Obergrenze von 3 Tagen steht nur bei `PATCH`, nicht hier. Wer alle 8 Stunden klickt, hat also einen Dauerzugang, auch zu Wohnungstüren.
- Ein „gültiges Token“ heißt laut Begriffsdefinition nur, dass der Status `aktiv` ist. Das Zeitfenster wird hier nicht geprüft. Wenn der Status nach Ablauf nicht automatisch wechselt (siehe Punkt 4), kann ein abgelaufener Link sich also selbst wieder zum Leben erwecken.

Lösung: Die Anfrage speichert nur einen Antrag (z. B. `verlaengerung_angefragt_bis`). `gueltig_bis` ändert sich erst mit der Freigabe. Die Freigabe prüft dieselbe 3-Tage-Grenze wie `PATCH` und informiert bei Wohnungstüren den Mieter, so wie es das Konzept vorsieht. Anfragen sind nur im laufenden Zeitfenster möglich, oder höchstens kurz danach.

**2. Gastzugang: 7 oder 14 Tage?**
Konzept (Abschnitt 3) und beide Portal-Endpunkte sagen 7 Tage, die Parametertabelle sagt 14. Wer die Tabelle als Konfiguration übernimmt, baut das Falsche. Legt einen Wert fest. Weil Haustür und Wohnungstür betroffen sind, würde ich ihn mit der Datenschutzbeauftragten abstimmen.

**3. Eine Wiederherstellung aus dem Backup kann Sperrungen rückgängig machen.**
Ihr sichert einmal pro Nacht. Fällt der Server tagsüber aus und ihr spielt das Backup vom Vorabend ein, dann sind alle Sperrungen des Tages verloren. Ein Zugang, der morgens wegen eines verlorenen Handys oder eines gekündigten Betriebs gesperrt wurde, ist danach wieder aktiv. Dass am selben Tag angelegte Zugänge fehlen, ist ärgerlich, aber harmlos. Die wiederbelebten Sperrungen sind ein Sicherheitsproblem. Mögliche Lösungen:
- Sperrungen und Ablaufzeiten laufend an einen zweiten Ort schreiben (Datenbank-Log-Shipping oder ein einfaches Sperr-Journal) und nach dem Restore wieder einspielen.
- Oder im Wiederherstellungsablauf festlegen: Nach dem Restore werden alle Zugänge gesperrt, die nach dem Backup-Zeitpunkt geändert wurden, und laufende Termine neu ausgestellt.

An der Entscheidung gegen HA ändert das nichts.

## Sollte im Dokument stehen, blockiert aber nicht

**4. Wie wird ein Zugang „abgeschlossen“?** Das Konzept sagt, der Zugang erlischt mit Ablauf des Zeitfensters oder mit Abschluss des Auftrags im ERP. Wie das technisch passiert, steht nirgends, für Gastzugänge dagegen schon (nächtlicher Abgleich). Bei einem nächtlichen Job öffnet ein Link noch bis zu einem Tag nach Auftragsabschluss. Schreibt fest, wann der Status wechselt und was „Token gültig“ für jeden Endpunkt bedeutet.

**5. Link-Seite außerhalb des Zeitfensters.** `GET /z/{token}` zeigt Adresse und Türen an, solange der Status `aktiv` ist, auch nach dem Zeitfenster. Ich würde nach Ablauf nur noch „Zugang abgelaufen“ anzeigen.

**6. Mietende.** Gastzugänge erlöschen erst mit dem nächtlichen Abgleich. Prüft beim Anlegen und Verlängern, ob das aktuelle Mietverhältnis noch besteht. Sonst kann ein ausgezogener Mieter bis zum nächsten Abgleich noch Gastzugänge für die Haustür anlegen, falls er sich weiter im Portal anmelden kann. Dazu gehört auch die Frage, was mit einem Handwerkerzugang zur Wohnungstür passiert, dessen Zustimmung noch vom Vormieter stammt.

**7. SMS-Erinnerung „24 h vor Ablauf“.** Das typische Zeitfenster ist Termin ± 1 h. Bei einem Zugang, der am selben Tag angelegt wird, liegt der Erinnerungszeitpunkt dann schon in der Vergangenheit. Bei einem Vorlauf von einigen Tagen geht die SMS vor dem Termin raus. Gemeint ist vermutlich eine Terminerinnerung, z. B. am Vortag oder X Stunden vor `gueltig_ab`. Bei mehrtägigen Zugängen wäre ein Hinweis kurz vor Ablauf sinnvoll.

**8. Kleinigkeiten in der API:** Bei Wohnungstüren erhält der Mieter laut Konzept bei jeder Öffnung eine E-Mail. In `POST /z/{token}/oeffnen` fehlt das noch. Außerdem kann `PATCH` das Zeitfenster beliebig verschieben, während sich die dokumentierte Zustimmung des Mieters auf einen bestimmten Termin bezieht. Ich würde verlangen, dass `PATCH` bei Wohnungstüren das Zeitfenster nur verlängert, aber nicht verschiebt. Für einen neuen Termin gibt es dann einen neuen Zugang mit neuer Zustimmung.

## Fazit

Wenn ihr Punkt 1 und 2 im Dokument korrigiert und für Punkt 3 einen Ablauf festlegt, könnt ihr im Januar loslegen. Die Punkte 4 bis 8 lassen sich in der ersten Umsetzungsphase klären. Sie sollten aber feststehen, bevor die ersten echten Wohnungstüren freigeschaltet werden.