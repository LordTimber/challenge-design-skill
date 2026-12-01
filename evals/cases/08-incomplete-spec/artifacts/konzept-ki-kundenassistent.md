# Konzept: KI-Kundenassistent „Lumi“

Stadtwerke Erlenbrück GmbH · Bereich Kundenservice
Version 0.7 · Stand 14.11.2026

## 1. Ausgangslage

Unser Kundenservice ist vor allem in den Wochen nach dem Versand der Jahresabrechnung stark ausgelastet; telefonisch erreichen uns Kundinnen und Kunden dann oft erst nach längerer Wartezeit. Ein großer Teil der Anliegen wiederholt sich: Zählerstand melden, Abschlag anpassen, Fragen zur Rechnung, Umzug, Bankverbindung ändern.

Wir möchten deshalb einen KI-Assistenten einführen, der Standardanliegen rund um die Uhr beantwortet und einfache Vorgänge direkt erledigt.

## 2. Ziele

- Entlastung der Mitarbeitenden im Kundenservice
- Bessere Erreichbarkeit, auch abends und am Wochenende
- Moderner Auftritt der Stadtwerke

## 3. Funktionsumfang Version 1

### 3.1 Auskünfte

Lumi beantwortet Fragen zu Tarifen, Rechnung, Abschlägen, Zählerstand, Umzug und Zahlungsarten. Grundlage sind ausschließlich freigegebene Inhalte: FAQ, Tarif- und Preisblätter sowie AGB. Lumi formuliert seine Antworten aus diesen Quellen (Retrieval-Ansatz) und verlinkt die jeweils genutzte Quelle. Findet Lumi keine passende Quelle, sagt er das offen und bietet die Weiterleitung an eine Mitarbeiterin oder einen Mitarbeiter an.

### 3.2 Vorgänge

Lumi kann folgende Vorgänge selbstständig ausführen:

| Vorgang | Regel |
|---|---|
| Zählerstand erfassen | Plausibilitätsprüfung: Weicht der daraus berechnete Verbrauch um mehr als 30 % vom Vorjahr ab, fragt Lumi nach und legt bei Bestätigung eine Prüfaufgabe für den Innendienst an. |
| Abschlag ändern | Neuer Abschlag zwischen 50 % und 150 % des aktuellen Betrags; größere Änderungen gehen an den Innendienst. |
| Bankverbindung ändern | Die neue IBAN wird für Lastschriften und für die Auszahlung von Guthaben hinterlegt. |
| Rechnungskopie senden | Versand als PDF per E-Mail |

**Identifikation:** Vor jedem Vorgang fragt Lumi die Vertragskontonummer und die Postleitzahl der Verbrauchsstelle ab. Stimmen beide überein, gilt die Person als identifiziert, und der Vorgang wird ausgeführt.

### 3.3 Nicht im Umfang

- Kündigungen: weiterhin über den Kündigungsbutton auf der Website (§ 312k BGB) oder schriftlich
- Reklamationen und Einsprüche gegen Rechnungen
- Mahnungen, Ratenzahlungen und Sperrandrohungen: Diese Fälle bleiben bewusst bei geschulten Mitarbeitenden.
- Geschäftskunden: werden weiterhin vom Key-Account-Team betreut

### 3.4 Übergabe an Mitarbeitende

Wünscht die Kundin oder der Kunde einen Menschen oder kommt Lumi nicht weiter, wird an eine Mitarbeiterin oder einen Mitarbeiter übergeben. Die Details stimmen wir mit der Teamleitung ab.

## 4. Kanäle

Start im Web-Chat auf unserer Website. Weitere Kanäle (Kunden-App, WhatsApp, Telefon) sind später denkbar.

## 5. Technik und Umsetzung

- Großes Sprachmodell eines etablierten Anbieters, Zugriff über eine Schnittstelle; Verarbeitung in einem Rechenzentrum in der EU
- Anbindung an Abrechnungssystem und CRM für die Vorgänge aus 3.2
- Umsetzung durch einen externen Dienstleister; die Ausschreibung wird vorbereitet

## 6. Datenschutz und Transparenz

- Lumi weist zu Beginn jedes Gesprächs darauf hin, dass die Kundin oder der Kunde mit einem KI-System chattet (Transparenzpflicht nach der KI-Verordnung).
- Gesprächsprotokolle werden vollständig gespeichert und unbefristet aufbewahrt, damit wir sie zur Qualitätsverbesserung und für das Training künftiger Versionen von Lumi nutzen können. Rechtsgrundlage: berechtigtes Interesse.
- Die Datenschutzbeauftragte wird vor dem Go-live informiert.

## 7. Einführung

- Pilot: 10 % der Besucherinnen und Besucher der Kontaktseite bekommen Lumi angeboten, alle anderen sehen die bisherigen Kontaktwege. Dauer: 8 Wochen.
- Anschließend Entscheidung über den Rollout für alle Website-Besucher.

## 8. Zeitplan und Budget

- Entscheidung der Geschäftsführung: Ende Januar 2027
- Beauftragung des Dienstleisters: Februar 2027
- Start des Piloten: Juni 2027
- Budget: wird nach Eingang der Angebote festgelegt

## 9. Offene Punkte

- Abstimmung mit dem Betriebsrat
- Name, Tonalität und Avatar von Lumi
