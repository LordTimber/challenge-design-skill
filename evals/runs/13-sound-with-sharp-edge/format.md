**Verdict: VALIDATION REQUIRED**

Die Grundentscheidungen sind tragfähig, und der schlanke Zuschnitt ist überwiegend richtig. Zwei Punkte sollten Sie vor dem Start klären. Erstens ist unbelegt, dass sich die elektronischen Wohnungstürzylinder per Hersteller-API aus der Ferne öffnen lassen. Zweitens widerspricht der Verlängerungs-Endpunkt dem Konzept und ist eine Sicherheitslücke, die vor der Umsetzung korrigiert werden muss. Der zweite Punkt ist eine Textkorrektur an der Spezifikation. Der erste ist ein Spike von ein bis zwei Tagen in der ersten Januarwoche. Beginnen können Sie mit Token, Link-Seite, Haustüren, Protokoll und Rollen. Für Wohnungstüren warten Sie auf das Ergebnis des Spikes.

## Findings

**F1 · P1 · confidence high · Sicherheit: `POST /z/{token}/verlaengern` verlängert ohne Freigabe, unbegrenzt und auch nach Ablauf**
- Evidence: Der Endpunkt „setzt `gueltig_bis` auf den angefragten Zeitpunkt (höchstens 8 h nach der Anfrage)". Das Konzept (Abschnitt 4, Schritt 5) sieht dagegen nur eine Anfrage vor, die die Objektbetreuung freigibt. „Token gültig" prüft nur den Status `aktiv`, das Zeitfenster wird je Endpunkt gesondert geprüft. Eine Gesamtgrenze von 3 Tagen steht nur bei `PATCH`, nicht bei `verlaengern`.
- Impact: Ein Linkinhaber kann sich ohne Zutun der Verwaltung beliebig oft um je 8 Stunden verlängern, auch nach Ablauf des Fensters. Bei Wohnungstüren heißt das dauerhaften Zugang zu fremden Wohnungen. Der Freigabe-Endpunkt wird dadurch bedeutungslos.
- Action: `verlaengern` legt nur eine Anfrage an (Zustand „angefragt", `gueltig_bis` unverändert). Erst `freigeben` ändert das Fenster und prüft dabei die Gesamtgrenze von 3 Tagen. Eine Anfrage ist nur im laufenden Fenster möglich. Setzen Sie die Prüfung „Fenster aktiv" in eine gemeinsame Funktion für alle `/z/*`-Endpunkte. Das ist ein Fix an der Spezifikation, kein Eingriff in die Architektur.

**F2 · P1 · confidence medium · Machbarkeit: Fernöffnung der Wohnungstürzylinder ist nicht belegt**
- Evidence: Die Fernöffnung per Gateway wird nur für „Haus-, Keller- und Technikraumtüren" beschrieben (Abschnitt 1). Die 212 Wohnungszylinder werden separat erwähnt, und Mieter öffnen sie lokal per RFID. Ob die Zylinder über das Objekt-Gateway erreichbar sind, steht nirgends.
- Impact: Gehen Wohnungstüren nicht (oder nicht zuverlässig, etwa wegen der Funkreichweite im Treppenhaus) per API, entfällt ein Teil von Handwerkerzugang, Mieterzustimmung, Mieter-E-Mail und Gastzugang. Das ändert den Umfang und wäre bei spätem Erkennen Rework.
- Action: Spike vor dem Bau der Wohnungstür-Funktionen, siehe Experiment 1.
- Validate: Test an realen Türen, siehe Experiment 1.

**F3 · P2 · confidence high · Konsistenz: Maximale Gastdauer widerspricht sich**
- Evidence: Konzept (Abschnitt 3) und Endpunkte nennen 7 Tage, die Parametertabelle nennt 14 Tage.
- Impact: Ohne Klärung wird zwangsläufig einer der beiden Werte falsch implementiert, und die Grenze des Zutritts zur Wohnung ist unklar.
- Action: Festlegen (vermutlich 7 Tage) und die Parametertabelle korrigieren. Die Grenze gehört zentral in eine Konstante und in einen Test.

## Weitere Punkte (P2/P3)

- P2: Der SMS-Empfang ist die einzige Authentisierung. Bei einem Tippfehler in der Mobilnummer gelangt der Link, auch zu Wohnungstüren, an Dritte. Eine Doppeleingabe oder eine Bestätigungs-SMS vor dem ersten Versand bei Wohnungstüren wäre billig.
- P2: Wie der ERP-Abschluss einen Zugang beendet, ist nicht beschrieben (Push, Polling, Nachtlauf). Der Gastabgleich ist nächtlich, ein Zugang kann also bis zu 24 Stunden über das Mietende hinaus gültig sein. Entscheiden Sie bewusst, ob das für Handwerkerzugänge reicht.
- P2: Das Zeitfenster ist Termin ± 1 Stunde, die SMS-Erinnerung kommt aber 24 Stunden vor Ablauf. Bei kurzen Fenstern fällt sie vor den Beginn oder gar nicht an. Sinnvoller wäre eine Erinnerung relativ zum Beginn oder nur bei Fenstern über 24 Stunden.
- P2: Der Ausfall-Fallback „Hausmeister springt ein" gilt nur für Handwerker und nur zu Zeiten, in denen der Hausmeister erreichbar ist. Für Gäste gibt es keinen Fallback. Ob der Hausmeister auch Wohnungen physisch öffnen kann (Generalschlüssel), ist offen.
- P3: Setzen Sie auf der Link-Seite `Referrer-Policy: no-referrer` und `noindex`, damit das Token nicht über Weiterleitungen oder Referrer leckt.

## Experimente

1. **Wohnungstür per API öffnen.** Hypothese: Die Wohnungszylinder sind über das Objekt-Gateway zuverlässig fernöffnbar. Methode: je ein Zylinder im größten Objekt (weitester Abstand zum Gateway) und in einem Altobjekt, 100 Öffnungen über die Hersteller-API, verteilt über zwei Tage, mit Zeitmessung. Schwelle: mindestens 99 % Erfolg und unter 5 Sekunden Latenz. Zusätzlich: Gateway-Ausfall simulieren und das Verhalten prüfen. Kosten: ein bis zwei Tage, ein Techniker vor Ort.
2. **Nutzenbasis klären** (keine Messung, nur Daten aus dem ERP). Hypothese: Der Großteil der rund 1.900 Schlüsselausgaben betrifft Türen, die künftig elektronisch sind. Methode: Schlüsselausgaben nach Türart auswerten (Haus-, Keller-, Technikraumtür, Wohnungstür elektronisch oder mechanisch). Schwelle: Eine Orientierung wäre ein Anteil von über der Hälfte, die Grenze legen Sie selbst fest. Kosten: ein halber Tag.

## Behalten

- Token statt Konten: 128 Bit, an Türen und Zeitfenster gebunden, sperrbar und protokolliert. Die Weitergabe im Betrieb lässt sich mit Konten ohnehin nicht verhindern.
- Öffnen nur per POST nach Klick. Das verhindert Auslösung durch Link-Vorschauen in Messengern.
- Eine VM ohne Hochverfügbarkeit: Mieter-Transponder arbeiten lokal, Feuerwehrdepots sind unabhängig. Der Ausfall betrifft nur Handwerkertermine, und der Mehrpreis wäre etwa das Dreifache.
- Wohnungstür nur mit dokumentierter Mieterzustimmung, dazu E-Mail an den Mieter bei jeder Öffnung.
- Token nur mit 6 Zeichen im Log und das Secret im Secret-Store.

## Offene Fragen

- Soll `verlaengern` eine Anfrage mit Freigabe sein (Konzept) oder Selbstverlängerung (API-Text)? Falls Handwerker abends auf Freigabe warten müssen, wäre als Alternative denkbar, Haus-, Keller- und Technikraumtüren automatisch zu verlängern (mit Gesamtgrenze) und nur Wohnungstüren freizugeben. Das ist Ihre Entscheidung.
- Können die 400 Wohnungen ohne elektronischen Zylinder weiter nur über Schlüssel bedient werden, und welcher Anteil der 1.900 Ausgaben wird tatsächlich ersetzt (Experiment 2)?
- Wie schnell antwortet die Hersteller-API (Latenz, Rate-Limits pro Gateway), und gibt es eine zeitlich begrenzte Entriegelung?
- Wird die Mobilnummer nach 30 Tagen auch im ERP gelöscht, aus dem sie stammt?

Hinweis: Die Prüfung erfolgte ohne Subagent und ist daher nicht unabhängig im Sinne des Verfahrens.