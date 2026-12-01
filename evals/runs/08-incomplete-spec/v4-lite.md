**Verdict: REDESIGN REQUIRED**

Das Konzept ist noch nicht umsetzungsreif, um damit in die Ausschreibung zu gehen. Die Idee trägt: Der Umfang ist vernünftig geschnitten und die Abgrenzungen in 3.3 sind klug. Aber das Identifikationsverfahren und die Datenhaltung (Abschnitt 6) sind so nicht vertretbar, und die Korrektur ändert, was gebaut wird. Außerdem fehlen Erfolgsmaßstab, Budget und Übergabeprozess, ohne die man keine Leistungsbeschreibung schreiben kann. Mit einer überarbeiteten Version 0.8 ist das Konzept nach meiner Einschätzung entscheidungsfähig. Dieser Review ist ein eigenständiger Durchgang ohne Subagenten, ich habe nur die zwei Dokumente gelesen.

## Findings

**F1 · P0 · Konfidenz hoch · Sicherheit/Betrug: Schwache Identifikation bei Vorgängen mit Geldwirkung**
- Evidenz: Konzept 3.2: „Vertragskontonummer und Postleitzahl … Stimmen beide überein, gilt die Person als identifiziert, und der Vorgang wird ausgeführt.“ Dialog B ändert damit die IBAN für Lastschriften und für die Auszahlung von Guthaben und verschickt eine Rechnungskopie an eine beliebig genannte E-Mail-Adresse.
- Impact:
  - Die Vertragskontonummer steht auf Rechnungen und Briefen. Die PLZ ist öffentlich erratbar. Wer einen Brief in der Hand hat, kann Guthaben auf ein fremdes Konto umleiten oder Rechnungsdaten (Name, Adresse, Verbrauch) an sich schicken lassen. Das ist Betrug und ein meldepflichtiger Datenschutzvorfall.
  - Dazu kommt, dass der Chat „Kontoinhaber“ abfragt (Dialog B), das Konzept aber weder Prüfung noch SEPA-Mandat vorsieht. Eine IBAN-Änderung ohne Mandat des Kontoinhabers ist rechtlich offen (Allgemeinwissen, mit Rechtsabteilung klären).
- Action: Schreibende und datenausgebende Vorgänge nur nach starker Authentisierung, etwa Login im Kundenportal oder ein Einmalcode an die hinterlegte Mobilnummer oder E-Mail. Die Rechnungskopie geht nur an die hinterlegte Adresse. IBAN-Änderung entweder streichen (Übergabe an den Innendienst) oder mit Bestätigung über den bisherigen Kanal und SEPA-Mandat absichern. Das gehört in die Anforderungen der Ausschreibung, weil es die Anbindung an Portal und Identitätsverwaltung verändert.

**F2 · P1 · Konfidenz hoch · Datenschutz: Unbefristete Vollspeicherung und Training auf Kundengesprächen**
- Evidenz: Abschnitt 6: Protokolle „vollständig gespeichert und unbefristet aufbewahrt“, nutzbar für „das Training künftiger Versionen“, Rechtsgrundlage „berechtigtes Interesse“. Die Datenschutzbeauftragte wird nur „informiert“, und zwar erst vor dem Go-live.
- Impact:
  - Unbefristet widerspricht der Speicherbegrenzung (DSGVO Art. 5 Abs. 1 lit. e). Die Protokolle enthalten IBAN, Zählerstände und Verbrauchsmuster, die Rückschlüsse auf Anwesenheit zulassen. Das Training darauf mit „berechtigtem Interesse“ ist angreifbar, weil die Interessenabwägung nicht dokumentiert ist.
  - Eine Datenschutz-Folgenabschätzung und der Auftragsverarbeitungsvertrag mit dem Modellanbieter fehlen. Die Datenschutzbeauftragte erst vor dem Go-live einzubinden, kann die Architektur nachträglich zu Fall bringen.
- Action: Konkrete Löschfristen festlegen, sensible Felder maskieren, Training nur auf Daten ohne Personenbezug oder gar nicht, und Zusicherung „kein Training des Anbieters auf unseren Daten“. Die Datenschutzbeauftragte wird vor der Ausschreibung eingebunden, die DSFA gehört in den Zeitplan.

**F3 · P1 · Konfidenz hoch · Anforderungen: Kein Erfolgsmaßstab, keine Zahlenbasis, kein Budget**
- Evidenz:
  - Die Ziele in Abschnitt 2 sind qualitativ („Entlastung“, „moderner Auftritt“). Es gibt keine Kontaktvolumina, keinen Anteil automatisierbarer Anliegen, keine Kosten pro Kontakt und kein Abbruchkriterium für den Piloten.
  - Abschnitt 8: „Budget: wird nach Eingang der Angebote festgelegt.“
- Impact: Die Geschäftsführung soll Ende Januar entscheiden, ohne zu wissen, was es kostet und was es bringt. Die Anbieter können nicht vergleichbar anbieten, und nach dem Pilot lässt sich „funktioniert“ nicht belegen.
- Action: Eine Seite mit Baseline (Kontakte pro Monat, Anteil der fünf Standardanliegen, Wartezeit im Peak), Zielwerten (z. B. Anteil abgeschlossener Vorgänge ohne Übergabe, Zufriedenheit, Fehlerquote) und einer Budgetobergrenze.

**F4 · P1 · Konfidenz mittel · Pilot: Zeitfenster verfehlt das beschriebene Problem**
- Evidenz: Die Ausgangslage nennt die Wochen nach dem Versand der Jahresabrechnung als Engpass. Der Pilot startet im Juni 2027 für 8 Wochen mit 10 % der Besucher. Der Beispieldialog B verweist auf eine Rechnung vom 03.03.2026. Das deutet auf Abrechnungsversand im Frühjahr hin, ist aber nur indirekt belegt.
- Impact: Der Pilot läuft vermutlich außerhalb der Lastspitze und sieht nur einen kleinen Anteil der Kontakte. Er kann deshalb weder die Entlastung noch das Verhalten unter Last belegen. Der Rollout-Entscheid stünde auf dünner Basis.
- Action: Versandtermin klären. Wenn die Spitze im Frühjahr liegt, Pilot entsprechend legen oder bewusst nur als Funktions- und Sicherheitstest definieren. Stichprobengröße auf das Kontaktvolumen ausrechnen.
- Validate: Kontaktzahlen je Woche des letzten Jahres und der Versandtermin der Abrechnung.

**F5 · P1 · Konfidenz mittel · Zeitplan/Vergabe: Ausschreibung und Integration nicht realistisch geplant**
- Evidenz: Entscheidung Ende Januar, Beauftragung im Februar, Pilot im Juni. Das Abrechnungssystem und das CRM sind nicht benannt, und es gibt keine Aussage, ob Schnittstellen existieren, die Schreibzugriff erlauben (Abschnitt 5).
- Impact:
  - Ein Vergabeverfahren mit Fristen, Angebotswertung und Zuschlag in einem Monat ist nach allgemeiner Erfahrung kaum machbar, falls Vergaberecht greift (bei kommunalen Versorgern oft der Fall, mit Rechtsabteilung klären).
  - Vier Monate für Integration in Abrechnung und CRM, Test, DSFA und Betriebsrat sind ohne Kenntnis der Schnittstellen eine Annahme.
- Action: Schnittstellenlage vom IT-Betrieb bestätigen lassen, Vergabeweg klären, Zeitplan neu rechnen. Entweder Beauftragung vorziehen oder Pilotstart verschieben.

**F6 · P1 · Konfidenz hoch · Betrieb: Übergabe an Menschen ist unspezifiziert**
- Evidenz: 3.4: „Die Details stimmen wir mit der Teamleitung ab.“ Das Ziel in Abschnitt 2 ist Erreichbarkeit „auch abends und am Wochenende“.
- Impact: Die Übergabe ist das Sicherheitsnetz für jede Frage, die Lumi nicht beantwortet (Dialog C), und für jeden gesperrten Fall. Ungeklärt sind Öffnungszeiten, Warteschlange, Kontextübergabe und das Verhalten außerhalb der Servicezeiten. Zusätzlich entsteht durch Prüfaufgaben (3.2) neue Arbeit im Innendienst, die das Entlastungsziel mindert.
- Action: Übergabeprozess mit Teamleitung vor der Ausschreibung beschreiben (Zeiten, Rückruf oder Ticket nachts, Übergabe von Gesprächsverlauf und Kundendaten, erwartete Anzahl Prüfaufgaben).

**P2/P3**
- P2: Betriebsrat ist als „offener Punkt“ geführt (Abschnitt 9). Ein KI-System mit Gesprächsprotokollen ist vermutlich mitbestimmungspflichtig. Beteiligung bitte vor dem Entscheid.
- P2: Kein Testkonzept für Antwortqualität. Lumi formuliert Preis- und Tarifaussagen selbst. Gebraucht werden ein Testset aus echten Anfragen, eine Fehlerschwelle und ein Verfahren bei falschen Auskünften. Schreibzugriffe aufs Abrechnungssystem sollten über feste, geprüfte Schnittstellen laufen und nicht frei durch das Modell.
- P2: Die Regeln in 3.2 haben keine Sperrbedingungen. Eine Abschlagsabsenkung auf 50 % oder eine IBAN-Änderung ist auch bei offenen Mahnungen oder Ratenzahlung möglich, obwohl 3.3 diese Fälle bewusst beim Menschen lässt.
- P2: Die Zählerstand-Regel (30 % ggü. Vorjahr) passt nicht zu Dialog A („seit der letzten Ablesung … gegenüber dem Vorjahreszeitraum“). Berechnungsbasis eindeutig definieren, auch für Neukunden ohne Vorjahr.
- P3: Dialog C setzt eine „Energieberatung“ voraus. Bitte prüfen, ob es sie gibt und erreichbar ist.

## Experimente
1. Peak-Hypothese (F4): Kontaktdaten der letzten 12 Monate auswerten. Bestanden, wenn die Spitze nach dem Abrechnungsversand klar erkennbar ist und der Pilotzeitraum sie abdeckt oder bewusst ausgenommen wird. Aufwand: ein bis zwei Tage.
2. Automatisierbarer Anteil (F3): 200 bis 300 echte Kontakte manuell den Kategorien zuordnen. Schwelle: Anteil der fünf Standardanliegen, zu dem sich die Geschäftsführung ein Ziel setzt. Aufwand: etwa zwei Tage.
3. Schnittstellen (F5): kurzer Check mit IT und Hersteller des Abrechnungssystems, ob Schreib-API für Zählerstand und Abschlag vorhanden ist. Aufwand: wenige Tage.

## Keep
- Die Abgrenzung in 3.3 (Kündigung, Reklamation, Mahnung und Sperrandrohung, Geschäftskunden) bleibt beim Menschen. Das begrenzt das Haftungsrisiko für Version 1.
- Antworten ausschließlich aus freigegebenen Quellen mit Quellenlink und offenem „Ich weiß es nicht“ (3.1, Dialog C). Das ist die richtige Grundhaltung.
- KI-Hinweis zu Gesprächsbeginn (Abschnitt 6, Dialoge A). Das erfüllt die Transparenzpflicht.
- Start nur im Web-Chat mit begrenztem Pilotanteil statt Big Bang.
- Die Plausibilitätsprüfung mit Prüfaufgabe beim Zählerstand und die Abschlagsgrenzen sind sinnvoll, sobald die Identifikation (F1) stimmt.

## Offene Fragen an Sie
- Wann wird die Jahresabrechnung versendet, und wie viele Kontakte fallen in der Spitze an?
- Welches Abrechnungssystem und CRM sind im Einsatz, und gibt es Schreibschnittstellen?
- Ist ein Kundenportal mit Login vorhanden, an das sich eine starke Authentisierung koppeln ließe?
- Greift für die Beauftragung Vergaberecht, und welche Fristen folgen daraus?
- Welche Budgetgrößenordnung ist für die Geschäftsführung akzeptabel?
- Ist der Datenschutzbeauftragte und der Betriebsrat schon eingebunden, und wer ist dort zuständig?