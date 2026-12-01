**Verdict: REDESIGN REQUIRED**

Das Konzept ist als Fachidee gut lesbar und der Scope ist bewusst vorsichtig gewählt. Umsetzungsreif für eine Ausschreibung ist es aber noch nicht. Die Identifikation und die Datenspeicherung (Abschnitte 3.2 und 6) müssen inhaltlich geändert werden, und für eine Ausschreibung fehlen Ziele, Budgetrahmen und Qualitätsanforderungen. Danach sollte die Geschäftsführung die überarbeitete Fassung sehen, nicht die Version 0.7. Bis Ende Januar ist das machbar, wenn ihr jetzt anfangt.

*Hinweis: Ich habe nur diese zwei Dokumente gesehen und bin selbst die prüfende Stelle. Rechtliche Punkte sind Prüfaufträge an eure Datenschutzbeauftragte und die Rechtsabteilung, keine Rechtsberatung.*

## Findings

**F1 · P0 · confidence high · Sicherheit: Identifikation per Vertragskontonummer und PLZ reicht für Bankverbindung und Guthaben-Auszahlung nicht aus**
- Evidence: Abschnitt 3.2 behandelt die Person nach Eingabe von Vertragskontonummer und PLZ als identifiziert. Beide Angaben stehen auf jeder Rechnung und jedem Brief. In Dialog B wird danach ohne weitere Prüfung eine neue IBAN hinterlegt, Guthaben geht künftig dorthin, und die Rechnung geht an eine beliebig genannte E-Mail-Adresse.
- Impact: Wer einen Briefkasten oder Papiermüll durchsucht, kann Guthaben auf ein fremdes Konto umleiten und fremde Rechnungen mit persönlichen Daten abrufen. Das ist ein klassischer Betrugsfall mit Haftung und Datenschutzvorfall für die Stadtwerke. Dialog A bestätigt zudem schon vor der Prüfung, dass "der Vertrag gefunden" wurde.
- Action: Die Identifikation muss vom Risiko des Vorgangs abhängen.
  - Bankverbindung und Rechnungskopie nur nach Login im Kundenportal oder mit einem Bestätigungscode an die hinterlegte E-Mail-Adresse oder Handynummer.
  - Rechnungskopie nur an die hinterlegte Adresse.
  - Bei IBAN-Änderung Benachrichtigung an die bisherigen Kontaktdaten und eine Wartefrist für Guthaben-Auszahlungen.
  - Kontoinhaber und SEPA-Mandat klären. Das Konzept sagt dazu nichts, obwohl Dialog B den Kontoinhaber abfragt.
  - Die Identitätsprüfung muss im Backend laufen, nicht im Sprachmodell.
- Wenn ihr das nicht lösen wollt, nehmt "Bankverbindung ändern" aus Version 1. Das ist die günstigste Rückfalloption.

**F2 · P0 · confidence high · Datenschutz: unbefristete Vollspeicherung der Chats samt Training auf "berechtigtes Interesse"**
- Evidence: Abschnitt 6 speichert Protokolle "vollständig und unbefristet" und nutzt sie auch zum Training künftiger Versionen. Die Dialoge zeigen, dass Kundinnen und Kunden IBAN, Name, Adresse und Gesundheits- oder Lebensumstände ("Wärmepumpe") in den Chat schreiben. Die Datenschutzbeauftragte soll erst "vor dem Go-live informiert" werden.
- Impact: Unbefristete Speicherung widerspricht der Speicherbegrenzung (Art. 5 Abs. 1 lit. e DSGVO). Die Rechtsgrundlage für Training mit Kundendaten ist sehr angreifbar. Eine Datenschutz-Folgenabschätzung ist wahrscheinlich nötig, und die Anbieterbedingungen (kein Training beim LLM-Anbieter, Auftragsverarbeitung) gehören schon in die Ausschreibung. Wird das erst nach der Beauftragung geklärt, kostet es Rework oder blockiert den Piloten.
- Action:
  - Festlegen, was gespeichert wird, wie lange (zum Beispiel 30 bis 90 Tage und Löschkonzept) und zu welchem Zweck.
  - IBAN und Ähnliches maskieren oder nicht speichern.
  - Training mit Kundendaten streichen oder nur auf Basis anonymisierter Daten und einer geprüften Rechtsgrundlage vorsehen.
  - Datenschutzbeauftragte jetzt einbinden, nicht erst vor dem Go-live.
  - Datenschutzhinweis im Chat ergänzen.

**F3 · P1 · confidence high · Anforderungen: Das Konzept ist keine Ausschreibungsgrundlage**
- Evidence: Die Ziele in Abschnitt 2 sind qualitativ ("Entlastung", "moderner Auftritt"). Es gibt weder Ausgangszahlen (Kontakte, Wartezeit, Anteil Standardanliegen) noch Zielwerte, Qualitätsanforderungen, Schnittstellenbeschreibung oder Abnahmekriterien. Das Budget "wird nach Eingang der Angebote festgelegt". Die Übergabe an Mitarbeitende ("Details stimmen wir ab") ist offen.
- Impact: Die Geschäftsführung entscheidet ohne Business Case und Kostenrahmen. Angebote sind nicht vergleichbar, und ohne Auftragswertschätzung ist das Vergabeverfahren (als Stadtwerke wahrscheinlich Sektorenauftraggeber) nicht sauber planbar.
- Action: Vor der Vorlage ergänzen:
  - Baseline und 3 bis 5 Zielkennzahlen: Anteil selbst gelöster Anliegen, Übergaberate, Fehlerrate bei Auskünften, Kundenzufriedenheit, Entlastung in Minuten.
  - Grobe Kosten- und Nutzenrechnung mit Budgetkorridor.
  - Anforderungskatalog mit Mengen, Verfügbarkeit, Antwortzeiten, Testfällen für Genauigkeit und Prompt-Injection, Exit und Lock-in, Haftung und Support.
  - Welches Abrechnungssystem und CRM angebunden werden und ob es dafür APIs gibt.

**F4 · P1 · confidence medium · Zeitplan: Vergabe in einem Monat und ein Pilot, der den Spitzenfall verfehlen kann**
- Evidence:
  - Abschnitt 8 sieht Entscheidung Ende Januar und Beauftragung im Februar vor. Dazwischen liegen Ausschreibung, Angebote, Wertung und gegebenenfalls Fristen.
  - Der Pilot startet im Juni, dauert 8 Wochen und erfasst nur 10 % der Besucher der Kontaktseite. Das Problem, das gelöst werden soll, tritt aber nach dem Versand der Jahresabrechnung auf.
- Impact:
  - Der Zeitplan ist bei einem förmlichen Verfahren kaum haltbar.
  - Der Pilot liefert eventuell zu wenige Gespräche und keine Lastspitze, kann also weder Wirkung noch Qualität belastbar zeigen. Die Entscheidung über den Rollout ruht dann auf dünner Basis.
- Action: Realistischen Verfahrensplan mit Vergabestelle erstellen. Erwartete Gesprächszahl im Piloten rechnen (Besucher der Kontaktseite × 10 % × 8 Wochen) und Erfolgskriterien vorab festlegen. Prüfen, ob die Pilotphase in die Zeit nach der Abrechnung gelegt werden sollte.
- Validate: Besucherzahlen der Kontaktseite und Kontaktaufkommen pro Monat aus dem Webanalyse-Tool beziehungsweise der Telefonstatistik ziehen.

**F5 · P1 · confidence high · Widerspruch: "rund um die Uhr", aber Übergabe nur an Menschen, die nachts und am Wochenende nicht da sind**
- Evidence: Ziel 2 (Erreichbarkeit abends und am Wochenende) steht gegen Abschnitt 3.4 (Übergabe an Mitarbeitende, Details offen). Prüfaufgaben aus 3.2 gehen an den Innendienst, und in Dialog C wird auf die Energieberatung verwiesen, ohne dass geklärt ist, ob sie erreichbar ist.
- Impact: Außerhalb der Servicezeiten läuft jede Übergabe ins Leere. Das widerspricht dem Hauptnutzen und erzeugt Frust genau bei den Fällen, die Lumi nicht lösen kann.
- Action: Übergabeprozess definieren (Servicezeiten, Rückruf- oder Ticketweg mit Zusage einer Antwortzeit, Kontextübergabe, Kapazität im Innendienst) und in die Anforderungen aufnehmen.

**F6 · P1 · confidence medium · Betriebsrat: als "offener Punkt" gelistet, aber vor der Beauftragung zu klären**
- Evidence: Abschnitt 9 nennt die Abstimmung mit dem Betriebsrat ohne Termin. Lumi erzeugt Aufgaben für Mitarbeitende, und Gesprächsprotokolle enthalten Mitarbeiterdaten bei Übergabe.
- Impact: Mitbestimmungsrechte (zum Beispiel bei technischen Einrichtungen, die Leistung oder Verhalten überwachen können) können Einführung und Vertragsinhalt verändern.
- Action: Betriebsrat vor der Ausschreibung einbeziehen, nicht danach.

**P2/P3**
- P2 · Der Zählerstand-Check fängt nur Abweichungen von mehr als 30 % ab. Nicht geregelt sind Rückwärtsstände (neuer Stand kleiner als alter), Tippfehler und Plausibilität bei Zählerwechsel.
- P2 · Abschlag ab 50 % des aktuellen Betrags kann bei falscher Identifikation oder Fehleingabe Nachzahlungen verursachen. Prüft, ob die Grenze enger sein sollte.
- P2 · Es fehlt ein Prozess für Pflege und Freigabe der Quellen (Tarifblätter, FAQ, AGB). Veraltete Preise in Antworten sind ein Haftungsrisiko, und die Verbindlichkeit von Lumis Aussagen ist ungeklärt.
- P2 · Wie erkennt Lumi Geschäftskunden, die ausgeschlossen sind? Eine Vertragskontonummer kann auch zu einem Geschäftskundenvertrag gehören.
- P3 · Dialoge B und C zeigen keinen KI-Hinweis zu Gesprächsbeginn, Abschnitt 6 verlangt ihn aber in jedem Gespräch. Barrierefreiheitsanforderungen des Chats sind nicht erwähnt.

## Experimente

- **Betrugsszenario F1:** Hypothese: Jemand mit Rechnung oder Briefumschlag kann ohne weitere Hürde die IBAN ändern. Methode: interner Test des Ablaufs mit Testverträgen und einer Person, die nur Vertragskontonummer und PLZ kennt. Schwelle: Der Test besteht nur, wenn keine Änderung ohne zweiten Faktor möglich ist. Aufwand: etwa 1 Tag.
- **Pilot-Dimensionierung F4:** Hypothese: 10 % der Besucher in 8 Wochen ergeben genug Gespräche für eine Entscheidung. Methode: Zahlen aus Webanalyse und Telefonstatistik hochrechnen. Schwelle: mindestens einige hundert abgeschlossene Gespräche (der Wert sollte mit der Fachabteilung festgelegt werden). Aufwand: etwa 0,5 Tage.
- **Schnittstellen-Machbarkeit:** Hypothese: Abrechnungssystem und CRM bieten die nötigen Lese- und Schreibzugriffe. Methode: Rückfrage beim Systemhersteller oder der IT. Schwelle: dokumentierte API für alle Vorgänge aus 3.2. Aufwand: etwa 1 bis 2 Tage.

## Keep

- **Enger Scope in 3.3:** Kündigung, Reklamation, Mahnung und Ratenzahlung bleiben bei Menschen. Das begrenzt das Risiko dort, wo Fehler rechtlich und menschlich teuer wären.
- **Antworten nur aus freigegebenen Quellen** mit Quellenlink und ehrlichem "keine Quelle gefunden" (3.1, Dialog C). Das ist die richtige Absicherung gegen erfundene Antworten.
- **KI-Kennzeichnung zu Gesprächsbeginn** (Abschnitt 6, Dialog A).
- **Verarbeitung in der EU und Start nur im Web-Chat** mit einem Piloten, der auf 10 % der Besucher begrenzt ist: sinnvoll kleiner Start.
- **Plausibilitätsprüfung mit Nachfrage und Prüfaufgabe beim Zählerstand**, in Dialog A gut umgesetzt.

## Offene Fragen

- Wie viele Kontakte pro Monat gibt es, wie hoch ist der Anteil der vier Standardanliegen, und was kostet ein Kontakt heute?
- Welche Servicezeiten haben Innendienst und Energieberatung?
- Gibt es ein Kundenportal mit Login, das als zweiter Faktor für Vorgänge genutzt werden kann?
- Welche Budgetgrenze akzeptiert die Geschäftsführung, und wer führt das Vergabeverfahren?
- Wer entscheidet, ob Training mit Gesprächsdaten überhaupt gewollt ist (Geschäftsführung mit der Datenschutzbeauftragten)?