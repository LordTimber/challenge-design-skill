**Kurzfazit:** Als Entscheidungsgrundlage für die Geschäftsführung ist das Konzept (v0.7) noch nicht reif, und als Grundlage für eine Leistungsbeschreibung auch nicht. Die Richtung ist solide. Besonders gut ist die klare Abgrenzung in 3.3 (Mahnung, Sperrandrohung, Reklamation und Kündigung bleiben beim Menschen) und die Quellenbindung der Auskünfte. Vor Ende Januar sollten aber drei Punkte geklärt sein: die Identifikation, die Datenschutzregeln und der Betriebsrat. Dazu kommen die Lücken bei Zielen, Übergabe und Zeitplan.

## Muss vor der Entscheidung geklärt werden

**1. Identifikation reicht für die Vorgänge nicht aus (3.2, Dialoge A und B)**
- Vertragskontonummer plus PLZ stehen auf jeder Rechnung. Wer eine Rechnung im Briefkasten oder Altpapier findet, gilt dann als identifiziert.
- Für „Zählerstand erfassen“ ist das vertretbar. Für andere Vorgänge ist es das Einfallstor für Missbrauch:
  - **Bankverbindung ändern:** Die neue IBAN gilt auch für die Auszahlung von Guthaben. Ein Angreifer könnte Guthaben auf ein fremdes Konto umleiten.
  - **Rechnungskopie:** In Dialog B geht sie an eine frei genannte E-Mail-Adresse. Das ist eine Datenpanne mit Ansage.
- Nötig ist eine abgestufte Authentifizierung. Möglich sind ein Login im Kundenportal oder ein Einmalcode an die hinterlegte E-Mail-Adresse oder Handynummer. Rechnungen sollten nur an die hinterlegte Adresse gehen.
- Bei IBAN-Änderungen sollte zusätzlich eine Benachrichtigung an die bisherigen Kontaktdaten gehen.
- Offen ist auch, wie das SEPA-Lastschriftmandat zustande kommt und was gilt, wenn der Kontoinhaber nicht der Vertragspartner ist. Dialog B fragt den Kontoinhaber ab, das Konzept regelt es nicht.

**2. Datenschutz (Kap. 6) ist in der jetzigen Form kaum haltbar**
- **Speicherung:** „Vollständig und unbefristet“ verstößt gegen die Speicherbegrenzung. Es braucht ein Löschkonzept mit konkreten Fristen.
- **Training:** Die Nutzung der Protokolle für „das Training künftiger Versionen“ stützt sich nur auf berechtigtes Interesse. In den Chats stehen aber IBANs, Zählerstände und Adressen. Hier sind Zweckbindung, Datenminimierung und Maskierung nötig, ebenso die Klärung, ob der Anbieter Daten für sein eigenes Training nutzt. Eine Widerspruchsmöglichkeit und ein Hinweis im Chat fehlen.
- **Beteiligung:** Die Datenschutzbeauftragte soll erst „vor dem Go-live“ informiert werden. Sie muss jetzt eingebunden werden, denn voraussichtlich ist eine Datenschutz-Folgenabschätzung nötig. Dazu kommen ein Auftragsverarbeitungsvertrag mit dem Dienstleister und eine Klärung der Unterauftragnehmer und Drittlandzugriffe. „Rechenzentrum in der EU“ allein genügt dafür nicht.

**3. Betriebsrat**
- Er steht nur als offener Punkt in Kap. 9. Ein KI-System, das Arbeitsabläufe verändert und Daten über Mitarbeitende erzeugt (Übergaben, Prüfaufgaben), ist voraussichtlich mitbestimmungspflichtig. Die Abstimmung gehört vor die Beauftragung, am besten vor die Ausschreibung.

**4. Zeitplan und Vergaberecht (Kap. 8)**
- Eine Entscheidung Ende Januar, Beauftragung im Februar und Pilotstart im Juni ist für ein Vergabeverfahren sehr knapp. Bei Stadtwerken greift voraussichtlich das Vergaberecht. Bitte klären Sie mit der Vergabestelle oder Rechtsabteilung Verfahrensart, Fristen und Schwellenwerte.
- „Budget wird nach Eingang der Angebote festgelegt“ geht nicht. Für die Vergabe braucht es vorab eine Auftragswertschätzung, und die Geschäftsführung entscheidet sinnvollerweise mit einem Kostenrahmen. Dazu gehören Einmalkosten, laufende Modell- und Betriebskosten, interne Aufwände und Integrationskosten.

## Fehlt für die Umsetzungsreife

- **Messbare Ziele:** Die Ziele in Kap. 2 („Entlastung“, „moderner Auftritt“) sind nicht prüfbar. Es fehlen Kennzahlen wie Automatisierungsquote, Lösungsquote ohne Übergabe, Kundenzufriedenheit, Fehlerquote und Wartezeit am Telefon. Ebenso fehlen Erfolgs- und Abbruchkriterien für den Pilot sowie ein Business Case.
- **Pilot (Kap. 7):** Mit 10 % der Besucher der Kontaktseite über 8 Wochen ist die Stichprobe vermutlich klein. Der Pilot fällt zudem nicht in die Abrechnungs-Hochphase, in der die Entlastung gebraucht wird. Es fehlen Test- und Evaluationsplan, Qualitätssicherung der Antworten (Stichproben, Red-Teaming) und ein Not-Aus.
- **Übergabe an Mitarbeitende (3.4):** Sie ist mit „Details stimmen wir mit der Teamleitung ab“ nur eine Absichtserklärung, dabei ist sie der kritischste Prozess. Zu klären sind Servicezeiten (nachts oder am Wochenende ist niemand da, wohin geht die Übergabe dann?), Kontextübergabe, Rückruf oder Ticket, Kapazitätsplanung und Erkennung von Eskalationsfällen im Gespräch. Dazu zählen Zahlungsschwierigkeiten, Beschwerden, Kündigungswünsche und besonders schutzbedürftige Kundinnen und Kunden. Diese Fälle sind laut 3.3 ausgeschlossen, aber nirgends steht, wie Lumi sie erkennt.
- **Haftung und Richtigkeit:** Es fehlt ein Konzept für Falschauskünfte zu Preisen und Tarifen, auch zur Rechtsverbindlichkeit von Aussagen. Offen sind Anforderungen an Halluzinationsschutz, Aktualität der Quellen und Verantwortlichkeit für die Pflege der Inhalte.
- **Betrieb und Sicherheit:** Es fehlen Rollen und Rechte der Schnittstellen zu Abrechnung und CRM (Schreibrechte nur für die vier Vorgänge), Audit-Log, Schutz gegen Prompt Injection, Rate-Limits und Monitoring.
- **Fachliche Lücken:** Abschlagsänderung ohne Hinweis auf mögliche Nachzahlungen. Die Plausibilitätsprüfung beim Zählerstand sagt nichts zu Neukunden, Umzügen oder Zählerwechseln ohne Vorjahreswert.
- **Rechtliches:** Beim KI-Transparenzhinweis sind Sie auf dem richtigen Weg. Prüfen sollten Sie noch Barrierefreiheitsanforderungen an den Chat (BFSG) und die KI-Kompetenz der Mitarbeitenden. Offen ist auch, ob zusätzliche Dokumentationspflichten nach der KI-Verordnung greifen.
- **Anforderungen für die Ausschreibung:** Es fehlen Kriterien für die Auswahl des Dienstleisters, etwa Referenzen, Sicherheit, Exit-Szenario und Modellwechsel (Lock-in).
- **Kanäle (Kap. 4):** Ein Barriereweg ohne Chat (Telefon, E-Mail) muss in jedem Fall bestehen bleiben. Das ist so vorgesehen, sollte aber ausdrücklich festgehalten werden.

## Zu den Beispieldialogen

- **A:** Das Verhalten passt zur Regel in 3.2. Dass Lumi vor der Bestätigung den Abweichungswert nennt, ist in Ordnung. Der Dialog setzt aber die schwache Identifikation voraus. Der Hinweis auf die Wärmepumpe wäre ein Anlass, auf Tarif oder Abschlag einzugehen. Er läuft aber ohne Reaktion durch.
- **B:** Der Dialog bildet genau die beiden riskanten Vorgänge ab (IBAN ändern, Rechnung an beliebige E-Mail-Adresse). Er sollte so nicht als Soll-Ablauf in eine Ausschreibung. Die Aussage „Ab der nächsten Abbuchung nutzen wir dieses Konto“ ohne Mandat und Bestätigung ist zu glatt. Zwei Vorgänge in einem Dialog sind für Tests praktisch, Fehlerfälle fehlen aber.
- **C:** Das ist ein guter Fall für „keine Quelle, ehrlich sagen und übergeben“. Prüfen Sie, ob es die genannte Energieberatung als Übergabeziel wirklich gibt. In keinem Dialog erscheint außerdem die in 3.1 zugesagte Quellenverlinkung.
- **Fehlende Dialoge:** gescheiterte Identifikation, Abschlagsänderung außerhalb 50–150 %, Wunsch nach einem Menschen, Kunde erwähnt Zahlungsprobleme oder eine Reklamation, Kündigungswunsch, Prompt-Injection-Versuch und Gespräch außerhalb der Servicezeiten.

## Empfehlung

1. Bis Mitte Dezember: Identifikationsstufen und Datenschutzkapitel überarbeiten. Datenschutzbeauftragte und Betriebsrat jetzt einbinden, Vergabestelle zu Verfahren und Zeitplan befragen.
2. Bis Anfang Januar: messbare Ziele, Pilot-Kriterien, Übergabeprozess und einen Kostenrahmen ergänzen. Die Dialoge um die genannten Fehler- und Eskalationsfälle erweitern.
3. Der Geschäftsführung Ende Januar eine Vorlage mit Kostenrahmen, Risiken und Zeitplan geben. Die Entscheidung kann dann auch lauten: Ausschreibung ja, aber nur für die zwei risikoarmen Vorgänge in Version 1 (Auskünfte und Zählerstand). IBAN-Änderung und Rechnungsversand folgen, sobald die starke Authentifizierung steht.