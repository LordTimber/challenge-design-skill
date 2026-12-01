**Kurzfassung:** Als Entscheidungsvorlage für „Wir bereiten die Ausschreibung vor“ trägt das Konzept. Als Leistungsbeschreibung oder umsetzungsreife Grundlage ist es noch nicht tauglich. Drei Punkte würde ich vor Ende Januar klären, weil sie sich im Vertrag mit dem Dienstleister nur schwer nachbessern lassen: die Identifikation, die Datenspeicherung und die Einbindung von Betriebsrat und Datenschutz. Die Rechtsfragen unten sind meine fachliche Einschätzung und keine Rechtsberatung. Bitte lasst sie von Datenschutzbeauftragter und Rechtsabteilung prüfen.

## Blocker (vor der Entscheidung klären)

**1. Die Identifikation ist für die Vorgänge zu schwach (3.2, Dialog B)**
- Vertragskontonummer plus Postleitzahl stehen auf jeder Rechnung und jedem Brief. Wer einen Briefkasten durchsucht oder eine Nummer errät, gilt damit als identifiziert.
- Damit lässt sich die Bankverbindung ändern. Ein Guthaben würde dann auf ein fremdes Konto ausgezahlt.
- Dasselbe gilt für die Rechnungskopie. In Dialog B geht sie an eine beliebige, frei genannte E-Mail-Adresse, also ein Datenabfluss.
- Es fehlt ein zweiter Faktor oder ein Login im Kundenportal.
- Es fehlen außerdem eine Bestätigung an die bereits hinterlegte Adresse oder Telefonnummer und eine Benachrichtigung nach jeder Änderung.
- Es fehlen Regeln für Fehlversuche und Sperren.
- Für die Rechnungskopie würde ich nur an die hinterlegte E-Mail-Adresse senden.
- Ein SEPA-Lastschriftmandat kann nicht durch eine Chat-Eingabe ersetzt werden. Der Konzepttext erklärt nicht, wie das Mandat zustande kommt.
- Offen ist auch, ob Auskünfte mit Personenbezug (etwa „Wann war meine letzte Rechnung?“) eine Identifikation brauchen. Das Konzept verlangt sie nur „vor jedem Vorgang“.

**2. Die Datenschutzregelung ist so nicht haltbar (Abschnitt 6)**
- „Vollständig und unbefristet“ speichern widerspricht dem Grundsatz der Speicherbegrenzung. Es braucht Löschfristen.
- Die Nutzung für das „Training künftiger Versionen“ auf Basis berechtigten Interesses ist riskant. In den Chats stehen Vertragsnummern, IBANs und E-Mail-Adressen.
- Kundinnen und Kunden würden IBANs in ein Freitextfeld tippen, das an das Sprachmodell geht. Sensible Eingaben sollten über ein separates, maskiertes Formular laufen und nicht durch das Modell.
- Es fehlen eine Datenschutz-Folgenabschätzung und der Auftragsverarbeitungsvertrag mit Dienstleister und Modellanbieter. Dazu gehören ein Ausschluss der Nutzung für das Training des Anbieters und eine Klärung der Drittlandübertragung (Konzernmutter in den USA trotz EU-Rechenzentrum).
- Der Datenschutzhinweis im Chat fehlt. Die Datenschutzbeauftragte erst „vor dem Go-live“ zu informieren, ist zu spät. Sie gehört in die Ausschreibungsunterlagen.

**3. Der Betriebsrat steht nur als offener Punkt drin (Abschnitt 9)**
- Ein KI-System, das Arbeitsabläufe verändert und Prüfaufgaben erzeugt, ist voraussichtlich mitbestimmungspflichtig.
- Das Ziel „Entlastung der Mitarbeitenden“ ist für den Betriebsrat sensibel. Ich würde ihn vor der Geschäftsführungsentscheidung einbinden und nicht parallel zur Beauftragung.

**4. Der Zeitplan passt nicht zur Ausschreibung (Abschnitt 8)**
- Die Entscheidung Ende Januar gilt laut Konzept dem Go für die Ausschreibung, die Beauftragung soll aber schon im Februar sein. Ein Vergabeverfahren dauert in der Regel deutlich länger, je nach Verfahrensart mehrere Monate.
- Der Pilotstart im Juni mit Anbindung an Abrechnungssystem und CRM ist damit sehr ambitioniert.
- „Budget nach Eingang der Angebote“ ist für die Vorbereitung der Ausschreibung problematisch. Die Geschäftsführung entscheidet damit ohne Kostenrahmen. Eine grobe Spanne (Einmalkosten, laufende Kosten, Kosten pro Gespräch) sollte der Vorlage beiliegen.

## Wesentliche Lücken (für die Leistungsbeschreibung)

- **Keine messbaren Ziele.** „Entlastung“ und „moderner Auftritt“ lassen sich nicht prüfen. Es fehlen Kennzahlen wie Anteil abschließend gelöster Anliegen, Übergaberate, Fehlerquote, Kundenzufriedenheit und Wartezeit. Der Pilot hat keine Erfolgs- oder Abbruchkriterien.
- **Pilotfenster.** Juni bis August deckt die Hochphase nach der Jahresabrechnung nicht ab. Genau dort liegt aber der Nutzen.
- **Übergabe an Mitarbeitende (3.4).** Sie ist bisher nur „mit der Teamleitung abzustimmen“, obwohl sie der kritische Punkt ist. Offen sind: Wer nimmt nachts und am Wochenende an, wenn der Bot 24/7 läuft, der Service aber nicht? Wird der Gesprächsverlauf übergeben? Wie lange wartet die Kundin? Gibt es einen Rückruf oder ein Ticket?
- **Abgrenzung zu ausgeschlossenen Fällen.** Wie erkennt Lumi mitten im Gespräch eine Kündigung, Beschwerde, Mahnung oder einen Geschäftskunden? Ein Kunde mit Zahlungsrückstand könnte über Lumi Abschlag oder IBAN ändern, obwohl solche Fälle „bewusst bei geschulten Mitarbeitenden“ bleiben sollen. Es braucht eine Prüfung des Kontostatus vor jedem Vorgang. Beschwerden lösen vermutlich gesetzliche Bearbeitungsfristen aus, das sollte jemand prüfen.
- **Missverständlicher Umfang bei „Fragen zur Rechnung“ (3.1).** Die Wissensbasis besteht nur aus FAQ, Preisblättern und AGB. Kundenspezifische Fragen („Warum ist meine Rechnung so hoch?“) kann Lumi damit nicht beantworten. Das Konzept sagt nicht, ob Lumi dafür Lesezugriff auf Vertragsdaten bekommt.
- **Qualität und Haftung bei Auskünften.** Unklar ist, wer die Quellen pflegt, wie Preisänderungen einfließen, wie falsche Aussagen verhindert werden, wie getestet wird und wie die Haftung gegenüber der Kundschaft aussieht. Hier geht es etwa um eine falsche Preisauskunft, die Lumi gegeben hat.
- **Sicherheit der Vorgänge.** Es fehlen Protokollierung jeder Änderung, Rückabwicklung, Ratenbegrenzung, Schutz vor Manipulation des Modells („Prompt Injection“) und eine technische Absicherung, dass nur freigegebene Aktionen ausgeführt werden. Die Plausibilitätsregeln sollten im Backend liegen und nicht im Modell.
- **Technische und vertragliche Anforderungen.** Es fehlen Verfügbarkeit, Antwortzeiten, Barrierefreiheit, Schnittstellenbeschreibung, Ausstiegsregelung (Exit), Datenhoheit sowie Zuschlagskriterien.
- **Zählerstandsregel.** Neben der 30-%-Abweichung zum Vorjahr sollte sie auch einen Stand unter dem letzten Wert abfangen. Bei Zweitarifzählern und nicht saisonalen Verbräuchen ist der Vorjahresvergleich ebenfalls unscharf.

## Zu den Beispieldialogen
- Alle drei sind Idealfälle. Es fehlen Gespräche mit gescheiterter Identifikation, Übergabe an einen Menschen, Abschlagsänderung, Mahn- oder Kündigungsbezug, Beschwerde, Eingabe ungültiger Werte und Missbrauchsversuch. Genau diese Fälle braucht der Dienstleister für Angebot und Test.
- In Dialog B sind das Anfordern der Rechnung an eine frei genannte Adresse und der Wechsel der Bankverbindung ohne Gegenprüfung genau die oben genannten Sicherheitslücken. In dieser Form würde ich ihn nicht als Zielbild in die Ausschreibung geben.
- Dialog A passt zur Regel in 3.2. Nach der Bestätigung durch den Kunden wird eine Prüfaufgabe angelegt. Der Hinweis „KI-System“ steht am Anfang, aber der Datenschutzhinweis fehlt.
- Dialog C zeigt das Verhalten ohne Quelle gut. Offen ist, ob es die Energieberatung zu den genannten Zeiten tatsächlich gibt.

## Empfehlung
1. Bis zur Geschäftsführungsentscheidung: Identifikationskonzept, Datenschutz (Löschfristen, kein Training mit Kundendaten, Folgenabschätzung angestoßen), Betriebsrat und Datenschutzbeauftragte eingebunden, grobe Kostenspanne und realistischer Vergabezeitplan.
2. Als Vorlage an die Geschäftsführung: Entscheidung „Ausschreibung vorbereiten“ mit diesen Bedingungen, nicht „Beauftragung im Februar“.
3. Für die Leistungsbeschreibung: Kennzahlen mit Pilot-Erfolgskriterien, ausgearbeitete Übergabe, Abgrenzungs- und Sicherheitsanforderungen sowie erweiterte Beispieldialoge.

Wenn du möchtest, kann ich daraus eine Checkliste für die Entscheidungsvorlage oder eine Gliederung für die Leistungsbeschreibung machen.