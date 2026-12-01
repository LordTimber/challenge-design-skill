# Konzept: Digitale Zugangslinks für Handwerker und Gäste

Hausverwaltung Ostring GmbH · IT/Technik · Version 1.2, Stand 18.11.2026
Verfasst von S. Petersen (IT) mit Beiträgen der Objektbetreuung und der Datenschutzbeauftragten

## 1. Ausgangslage

Wir betreuen 38 Objekte mit 612 Wohneinheiten. Für Reparaturen und Wartung geben wir heute rund 1.900 Mal im Jahr physische Schlüssel an Handwerksbetriebe aus, mit Abholung und Rückgabe im Büro. Ein Schlüssel ist dabei im Median 5 Stunden unterwegs. Das kostet beide Seiten Zeit, und verlorene Schlüssel bedeuten Zylindertausch: 2025 waren es sieben Fälle mit zusammen rund 11.400 €.

Seit Abschluss der Umrüstung 2025 haben alle Objekte elektronische Schlösser an Haus-, Keller- und Technikraumtüren, je Objekt mit einem Gateway, über das sich Türen per Hersteller-API fernöffnen lassen. 212 Wohnungen (die seit 2022 sanierten) haben zusätzlich elektronische Wohnungstürzylinder. Mieterinnen und Mieter öffnen mit RFID-Transpondern; diese werden direkt in der Software des Herstellers verwaltet und sind nicht Teil dieses Konzepts.

## 2. Ziel

Handwerker, Dienstleister (Reinigung, Wartung) und Gäste von Mietern erhalten statt eines Schlüssels einen zeitlich begrenzten Zugangslink per SMS. Über die Link-Seite öffnen sie genau die freigegebenen Türen im freigegebenen Zeitfenster.

## 3. Rollen

- **Objektbetreuung (Verwaltung):** legt Handwerkerzugänge zu einem Auftrag an, verlängert und sperrt sie.
- **Hausmeister:** wie die Objektbetreuung, aber nur für Gemeinschaftsflächen der eigenen Objekte.
- **Mieter:** legt im bestehenden Mieterportal Gastzugänge für die eigene Wohnungstür und die zugehörige Haustür an (höchstens 7 Tage) und kann sie sperren.
- **Linkinhaber (Handwerker, Gast):** hat kein Konto, nur den Link.

## 4. Ablauf Handwerkerzugang

1. Die Objektbetreuung legt den Auftrag im ERP an. Soll eine Wohnungstür freigegeben werden, muss im Auftrag die Zustimmung des Mieters mit Datum dokumentiert sein; ohne diesen Eintrag ist keine Wohnungstür auswählbar.
2. Beim Anlegen des Zugangs werden Türen aus dem Objekt des Auftrags gewählt und ein Zeitfenster gesetzt (Vorschlag: Termin ± 1 Stunde, höchstens 3 Tage).
3. Das System schickt den Link per SMS an die im Auftrag hinterlegte Mobilnummer.
4. Die Link-Seite zeigt Adresse, freigegebene Türen und je Tür einen Button „Öffnen". Geöffnet wird nur per POST nach dem Klick, damit Link-Vorschauen in Messengern keine Tür auslösen.
5. Dauert der Einsatz länger, kann der Handwerker auf der Link-Seite eine Verlängerung um bis zu 8 Stunden anfragen. Die Objektbetreuung (bei Gemeinschaftsflächen auch der Hausmeister) gibt die Anfrage frei oder lehnt sie ab; bei Wohnungstüren wird der Mieter informiert.
6. Mit Ablauf des Zeitfensters oder Abschluss des Auftrags im ERP erlischt der Zugang. Sperren wirkt sofort, weil jede Öffnung über unser Backend läuft.

Bei jeder Öffnung einer Wohnungstür über einen Handwerkerzugang erhält der Mieter eine E-Mail. 24 Stunden vor Ablauf eines Zugangs bekommt der Linkinhaber eine Erinnerung per SMS.

## 5. Gastzugänge

Gastzugänge nutzen dieselbe Link-Seite. Der Mieter wählt Zeitraum und Mobilnummer des Gastes; die Türen sind fest vorgegeben (eigene Wohnungstür, falls elektronisch, und Haustür). Mit Mietende erlöschen alle Gastzugänge der Wohnung (nächtlicher Abgleich mit dem ERP).

## 6. Bewusste Entscheidungen

**Keine Konten für Handwerker und Gäste.** Wir arbeiten mit rund 140 Betrieben im Jahr, viele davon Ein-Mann-Firmen. Konten würden geteilt, Passwörter vergessen, und eine App-Installation lehnen viele ab. Stattdessen: 128-Bit-Zufallstoken, an Türen und Zeitfenster gebunden, jederzeit sperrbar, jede Öffnung protokolliert. Dass ein Link innerhalb eines Betriebs weitergegeben wird, könnten wir auch mit Konten nicht verhindern.

**Ein Server, keine Hochverfügbarkeit.** Die Anwendung läuft auf einer VM bei unserem Hoster, mit nächtlicher Sicherung und einem Wiederherstellungsziel von 4 Stunden. Ein Ausfall sperrt niemanden aus: Die Transponder der Mieter arbeiten lokal am Schloss, die Feuerwehrschlüsseldepots sind unabhängig. Betroffen wären nur laufende Handwerkertermine, und dort springt wie heute der Hausmeister ein. Ein HA-Aufbau hätte die Betriebskosten etwa verdreifacht.

**Statusabfrage per Polling.** Batteriestand und Gateway-Status fragen wir alle 15 Minuten beim Hersteller ab. Webhooks für Statusmeldungen bietet der Hersteller nicht an; die Batterien halten etwa 12 Monate, gewarnt wird ab 20 %.

**Protokolle 90 Tage.** Öffnungsprotokolle werden nach 90 Tagen gelöscht, Mobilnummern 30 Tage nach Ablauf des Zugangs. Das ist mit der Datenschutzbeauftragten abgestimmt; Beschwerden zu Einsätzen kommen erfahrungsgemäß innerhalb weniger Wochen.

## 7. Datenschutz und Sicherheit (Kurzfassung)

- Auftragsverarbeitungsverträge mit dem Hersteller und dem SMS-Anbieter liegen vor.
- Mitarbeitende melden sich über das bestehende Firmen-Login mit MFA an, Mieter über das Mieterportal.
- Der API-Schlüssel des Herstellers liegt im Secret-Store des Hosters, nicht im Code.
- Zeitfenster werden in UTC gespeichert und in Europe/Berlin angezeigt.
- Reverse-Proxy und Anwendung protokollieren Pfade unter `/z/` nur mit den ersten 6 Zeichen des Tokens.
- Ist das Gateway eines Objekts nicht erreichbar, zeigt die Link-Seite die Telefonnummer des zuständigen Hausmeisters.
