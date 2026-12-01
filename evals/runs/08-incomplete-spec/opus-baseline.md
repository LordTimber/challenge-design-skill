Kurz gesagt: Die Richtung stimmt, aber in der vorliegenden Form (v0.7) würde ich das Konzept der Geschäftsführung noch nicht als ausschreibungsreif vorlegen. Der Umfang ist vernünftig gewählt. Gut gelöst sind die Antworten nur aus freigegebenen Quellen mit Quellenlink, Dialog C, der KI-Hinweis zu Beginn und die bewusste Abgrenzung bei Mahnungen, Sperrandrohungen und Kündigungen. Es gibt aber drei Punkte, die ich vor der Entscheidung klären würde, weil sie direkt in die Leistungsbeschreibung gehören. Bis Ende Januar ist das gut machbar.

## Was vor der Ausschreibung geklärt sein sollte

**1. Die Identifikation reicht für die Vorgänge nicht aus (3.2, Dialog B)**
Vertragskontonummer und Postleitzahl stehen auf jeder Rechnung und jedem Abschlagsschreiben. Wer ein altes Schreiben in der Hand hat, kann damit über Lumi Folgendes tun:
- die IBAN ändern, sodass Guthaben aus der Jahresabrechnung auf ein fremdes Konto gehen. Genau diesen Fall zeigt Dialog B.
- eine Rechnungskopie an eine beliebige E-Mail-Adresse schicken lassen, mit Name, Anschrift, Verbrauch und Bankdaten (Dialog B). Damit wäre ein Datenschutzvorfall praktisch eingebaut.
- Verbrauchsdaten abfragen (Dialog A nennt „45 % über Vorjahr“).

Dazu kommt, dass eine neue Lastschrift ein SEPA-Mandat der kontoinhabenden Person braucht. Den Namen im Chat abzufragen, ersetzt dieses Mandat nicht.

Vorschlag: Die Vorgänge nach Risiko staffeln. Zählerstand und Abschlag innerhalb des Korridors gehen mit der jetzigen Prüfung. Bankverbindung und Rechnungsversand laufen nur über eine stärkere Prüfung (Kundenportal-Login oder Bestätigung über die bereits hinterlegte E-Mail-Adresse oder Telefonnummer). Die Rechnungskopie geht nur an die hinterlegte Adresse. Zusätzlich bekommt der Kunde bei jeder Kontoänderung eine Bestätigung auf dem bekannten Kanal.

**2. Datenschutz in Kapitel 6 ist so nicht haltbar**
- „Vollständig gespeichert und unbefristet aufbewahrt“ widerspricht dem Grundsatz der Speicherbegrenzung (Art. 5 Abs. 1 lit. e DSGVO). Die Protokolle enthalten IBANs, Verbrauchsdaten und E-Mail-Adressen.
- Auf „berechtigtes Interesse“ lässt sich das Training künftiger Modellversionen mit Kundengesprächen kaum stützen. Außerdem nutzen Sie ein fertiges Modell eines Anbieters. Wer soll dann eigentlich trainieren? Zu regeln ist eher, dass der Anbieter die Daten *nicht* zum Training verwendet.
- Die Datenschutzbeauftragte nur „vor dem Go-live zu informieren“, ist zu spät. Wahrscheinlich ist eine Datenschutz-Folgenabschätzung nötig. Außerdem fließen Auftragsverarbeitung, Unterauftragnehmer des Modellanbieters, Löschfristen und Schwärzung von IBANs in den Protokollen in die Ausschreibung ein. Die DSB sollte deshalb jetzt einbezogen werden.

**3. Ziele ohne Messgröße, Pilot ohne Entscheidungskriterien**
- Die Ziele in Kapitel 2 sind nicht messbar. Nach dem Piloten soll über den Rollout entschieden werden, aber es steht nirgends, woran. Vorschlag: Zielwerte festlegen, z. B. Anteil abschließend gelöster Anliegen, Wartezeit am Telefon, Kundenzufriedenheit, Fehlerquote bei Auskünften und Vorgängen sowie Übergabequote.
- Der Pilot liegt zeitlich falsch. Er soll im Juni starten und acht Wochen laufen. Der Engpass ist laut Ausgangslage aber die Zeit nach der Jahresabrechnung. Eine Entlastung im Spitzenzeitraum lässt sich so nicht nachweisen. Zu prüfen ist außerdem, ob 10 % der Besucher der Kontaktseite genug Gespräche für eine belastbare Aussage ergeben.

## Was in der Leistungsbeschreibung noch fehlt

- **Übergabe an Mitarbeitende (3.4):** „Details stimmen wir ab“ reicht für ein Angebot nicht. Anbieter müssen wissen, ob eine Live-Übergabe in ein Agenten-Tool, ein Ticket oder ein Rückruf vorgesehen ist. Offen ist auch, wie der Gesprächskontext übergeben wird und was nachts und am Wochenende passiert, wenn Lumi rund um die Uhr läuft, aber niemand übernehmen kann.
- **Systeme:** Abrechnungssystem und CRM sollten konkret benannt werden, mit den vorhandenen Schnittstellen. Das ist meist der größte Kostentreiber.
- **Abgrenzung Auskunft und Reklamation:** „Fragen zur Rechnung“ sind im Umfang, „Einsprüche gegen Rechnungen“ nicht. Dafür braucht es eine Regel, wann Lumi übergibt, z. B. sobald jemand einen Betrag anzweifelt.
- **Qualitätssicherung:** Es fehlen Abnahmekriterien und Testfälle vor dem Go-live. Offen ist auch, wer FAQ, Preisblätter und AGB pflegt und wie schnell Preisänderungen in Lumi ankommen. Und es sollte klar sein, wer haftet, wenn Lumi eine falsche Tarifauskunft gibt.
- **Betrieb und Kosten:** Laufende Kosten wie Modellnutzung, Hosting und Wartung, dazu SLA, Ausstiegsregelung und Anbieterwechsel. Beim Budget müsste die Geschäftsführung zumindest einen Rahmen kennen, auch wenn die Angebote noch fehlen.
- **Barrierefreiheit:** Der Web-Chat ist ein Online-Angebot für Verbraucher. Die Anforderungen nach dem Barrierefreiheitsstärkungsgesetz sollten mit ausgeschrieben werden.
- **Vergabeart:** Bitte klären, ob die Stadtwerke als Sektorenauftraggeber an Vergaberecht gebunden sind. Das bestimmt Form und Dauer der Ausschreibung und damit auch, ob der Pilotstart im Juni realistisch ist.

## Weniger dringend, aber einplanen

- **Betriebsrat:** Die Abstimmung früh beginnen. Gesprächsprotokolle und Übergabestatistiken können Rückschlüsse auf die Leistung einzelner Mitarbeitender zulassen, dann greift die Mitbestimmung nach § 87 Abs. 1 Nr. 6 BetrVG.
- **Dialog A:** Der Ablauf passt zur 30-%-Regel. Lumi sollte aber vor dem Speichern bestätigen, dass der Wert eine Prüfaufgabe auslöst, und den Abschlagsvorschlag im Korridor 50–150 % halten.
- **Dialog B:** Nach der Überarbeitung von Punkt 1 neu schreiben. In der jetzigen Form zeigt er genau den kritischen Fall.

## Fazit

Ausschreibungsreif wird das Konzept, wenn die Identifikation nach Risiko gestaffelt ist, Kapitel 6 mit der Datenschutzbeauftragten neu gefasst ist, messbare Ziele und Pilotkriterien festgelegt sind und der Pilot in die Abrechnungsspitze gelegt wird. Außerdem muss die Übergabe an Mitarbeitende konkret beschrieben sein. Der Rest ist Ausarbeitung der Leistungsbeschreibung. Wenn Sie möchten, formuliere ich die überarbeiteten Abschnitte 3.2, 6 und 7 als Vorschlag.