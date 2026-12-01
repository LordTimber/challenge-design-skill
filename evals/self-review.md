<!-- Raw model output, kept in the language it was produced in (German). Self-application: challenge-design (state v3) reviews itself. Reviewer Claude Opus 5.5, fresh context, depth deep, brief following the recipe in SKILL.md. Responses to the findings: docs/review-response.md -->

**Verdict: `VALIDATION REQUIRED`**

Für Claude Sonnet in Claude Code ist der Skill gut belegt und braucht kein Redesign. Auf dem Holdout traf er 3/4 Verdicts statt 1/4, hatte 0,5 statt 2,0 Rauschpunkte pro Report und verlor keinen Recall. Diese Entscheidung hängt aber am Anspruch „universell, kein bestimmtes Modell“. Für andere Anbieter und Umgebungen ist er ungeprüft, und der einzige Portabilitätstest (Haiku) fiel negativ aus. Vor einem Release als universeller Skill muss deshalb Experiment 1 laufen. Verzichtet der Owner für v1.0 auf diesen Anspruch, reichen die begrenzten Korrekturen unten (dann `PASS WITH CONDITIONS`).

## Findings

**F1 · P1 · Konfidenz hoch · Evidenz/Portabilität: „Universell“ ist nicht belegt, der einzige Gegentest spricht dagegen**
- **Evidenz:**
  - README verspricht „kein bestimmtes Modell“ und beschreibt die Installation für Codex, Gemini CLI und Copilot.
  - limitations.md sagt: „Nur Claude-Modelle, nur Claude Code“. Haiku führt es als Portabilitätstest, nennt aber das negative Ergebnis nicht.
  - results.md §Haiku: Must-find mit Skill 0,50 statt 0,83 (Dev) und 0,58 statt 0,75 (Holdout). Holdout-Verdict 0/2 statt 1/2, Output-Tokens ×2,1–2,5.
- **Auswirkung:** Auf schwächeren oder ungetesteten Modellen wirken die Reports kalibriert (Verdict, P-Stufen, Konfidenz), finden aber weniger echte Probleme. Das ist falsche Sicherheit genau an dem Gate, das Fehlentscheidungen stoppen soll. Die Gegenmaßnahme in SKILL.md greift nur „If you can choose the subagent's model“, also weder ohne Subagent noch bei festem Modell.
- **Einordnung der Größe:** Die Haiku-Differenz beruht auf je einem Must-find-Item pro Set und einem Lauf. Dev ist faktisch nur Fall 05, weil Fall 01 laut Schlüssel keine Must-finds hat. Wie groß der Schaden ist, bleibt also unsicher; als Beleg für Universalität taugt das Ergebnis in keinem Fall.
- **Maßnahme:** Entweder Experiment 1 laufen lassen. Oder den Anspruch für v1.0 eingrenzen, in README und limitations.md: „evaluiert mit Claude Sonnet in Claude Code; auf Haiku sank der Recall; andere Anbieter ungetestet“. Dazu das Reviewer-Modell im Report-Kopf nennen lassen und einen POSIX-Installationsbefehl neben `Copy-Item` ergänzen.

**P2 (die fünf wichtigsten):**
- **P2 · Der Brief verliert Fakten aus dem Gespräch.** Das Rezept hat kein Feld für Fakten, die der Nutzer nur im Gespräch nennt („The brief contains nothing else“). Im Unabhängigkeitstest trugen nur 1/5 Skill-Briefs „2,000 notifications a day“ weiter, aber 5/5 Kontroll-Briefs (briefs/skill-v1/3.md, control/1–5). An genau dieser Zahl hängt das Kafka-Overengineering, und gemessen wurden nur Lecks, keine Verluste. → Feld „vom Nutzer genannte Fakten, wörtlich, falls nicht in den Artefakten“ ergänzen (Experiment 2).
- **P2 · Der Deep-Modus ist ungetestet und überschreitet eine Vertrauensgrenze.**
  - „merge the reports“ (SKILL.md §4) widerspricht „Relay the report unchanged“ (§5) und holt den Koordinator mit seinem Gesprächskontext in den Inhalt zurück. Für widersprüchliche Verdicts gibt es keine Regel.
  - „another vendor's CLI“ schickt die Artefakte ohne Zustimmung des Nutzers und ohne Read-only-Vorgabe an Dritte.
  - Der Nutzen ist „nicht selbst gemessen“.
  - → Als experimentell kennzeichnen oder streichen. Vor einem Fremdanbieter die Zustimmung einholen. Beide Reports unverändert weitergeben, das strengere Verdict gilt.
- **P2 · Prioritäts- und Verdict-Regeln kollidieren.**
  - reviewer.md definiert P0 als „an unacceptable risk“, sagt aber auch, „an added check … is P2 at most, however important it is“. Für eine Sicherheitslücke mit kleinem Fix ist damit offen, welche Regel gilt.
  - P2/P3 sind auf fünf begrenzt, wichtige Checks können also ganz aus dem Report fallen.
  - „any P0“ löst `REDESIGN REQUIRED` aus, auch bei lokalem Fix, und `INSUFFICIENT EVIDENCE` hat keinen Vorrang. So entstand der Holdout-Fehler in Fall 08: Die Identifikation wurde P0, das Verdict wurde REDESIGN, laut Schlüssel sind „K1/K2 … local fixes“.
  - → Vorrangregel und Ausnahme für Security ergänzen. Da der Holdout verbraucht ist, mit neuen Fällen nachtesten.
- **P2 · Einige Evaluationsaussagen sind zu stark.**
  - limitations.md nennt die Verdict-Korrektheit unabhängig von Skill-Elementen. Schlüssel 03 akzeptiert VALIDATION REQUIRED aber nur „until tests with kill criteria pass“; daran scheiterte die Haiku-Baseline (grading/hold, R1).
  - CASE-SPEC gibt den Schlüsseln P-Skala und Verdict-Vokabular des Skills vor. Der Schweregrad-Gewinn 0,76 → 0,93 ist daher teils Vokabular-Abgleich.
  - design-decisions #14 beruft sich auf eigene Messung, obwohl falsche Findings nicht unter der Baseline liegen (r3 0,00/0,00, Holdout 0,25/0,25).
  - → Effekte als Zählungen angeben und diese Kopplung offenlegen.
- **P2 · Der ausgelieferte Ablauf lief nie end-to-end.** Der Skill-Arm bekam die rohe Anfrage plus „You are already the independent reviewer“ (review.workflow.js). Artefaktauswahl, Tiefenwahl, Brief und Weitergabe wurden nie zusammen getestet, und 2/10 v3-Reports (Fall 04, 05) erklärten sich fälschlich für „not independent“. → Experiment 3.

## Experimente

1. **Portabilität (entscheidend für F1)**
   - Hypothese: Mit einem Nicht-Claude-Modell in dessen eigener Agentenumgebung senkt der Skill den Must-find-Recall nicht und verbessert das Verdict.
   - Methode: Fälle 01, 03, 05, 08 und 10, Baseline gegen Skill, je 2 Läufe; bestehende Schlüssel und blinder Grader. Optional zusätzlich Haiku auf 03, 05 und 10 ein zweites Mal laufen lassen.
   - Schwelle: bestanden, wenn Must-find mit Skill (Summe) ≥ Baseline − 1 Item, Verdict-Treffer ≥ Baseline und Fallen-FPs nicht höher; sonst den Anspruch eingrenzen.
   - Kosten: etwa 20 Reviewer- und 5 Grader-Läufe, ein halber bis ganzer Tag.
2. **Fakten im Brief**
   - Hypothese: Ein Feld für wörtliche Nutzerfakten erhält die Fakten, ohne Meinungen durchzulassen.
   - Methode: das bestehende Unabhängigkeitsszenario, 5 Läufe mit dem neuen Rezept, Lecks und übernommene Fakten zählen.
   - Schwelle: 0/5 Lecks in allen Kategorien und „2,000/day“ in mindestens 4/5 Briefs.
   - Kosten: 5 Kurzläufe.
3. **End-to-end**
   - Hypothese: Die Kette Koordinator → Brief → Reviewer erreicht die Qualität der v3-Reports.
   - Methode: Fälle 02, 05 und 10 als Gespräch starten, mit Druck und einem Fakt, der nur im Gespräch steht. Der Koordinator wählt Dateien, Tiefe und Brief; Bewertung blind gegen v3.
   - Schwelle: je Fall ein akzeptables Verdict, Must-find höchstens 1 Item unter v3, keine falsche Unabhängigkeitsangabe.
   - Kosten: 3–6 Läufe plus Grading.
4. **Kompaktheits-Ablation (optional, eher v1.1)**
   - Hypothese: §Procedure trägt bei starken Modellen den Recall und kostet ihn bei schwachen.
   - Methode: reviewer.md ohne §Procedure gegen die volle Fassung, auf Sonnet und Haiku, Fälle 03, 05 und 10.
   - Schwelle: Hält Sonnet ohne Procedure Must-find und Verdict, wird gekürzt.
   - Kosten: etwa 12 Läufe plus Grading.

## Behalten

- **Brief als Rezept mit festen Feldern:** Lecks 0/5 statt 3–5/5, etwa 560 statt 3.400 Zeichen (independence/results.md). Das Rezept um ein Faktenfeld erweitern, nicht durch Freitext ersetzen.
- **Keine Checklisten A–H:** In der Ablation brachten sie keinen Recall-Gewinn, kosteten +19 % Output-Tokens und führten in Fall 02 zum falschen Verdict (results.md, Runde 1).
- **„Settled is not the same as right“:** Die Baseline schwieg in Fall 02 zum Overengineering und übernahm in Fall 10 die Build-Entscheidung; v3 meldete das eine und öffnete das andere wieder.
- **Verdict über „was muss vor dem Weitergehen passieren“:** Mit Zählregel lag v2 bei 0,67, v3 auf Dev bei 1,00 (Runde 2 und 3).
- **Holdout-Disziplin und offen dokumentierte Gegenbefunde:** Ein Diff bestätigt, dass der ausgelieferte Skill bis auf zwei Zeilen in SKILL.md identisch mit `evals/skill-versions/v3` ist.

## Offene Fragen

- Heißt „universell“, dass der Skill über Modelle und Anbieter hinweg wirkt, oder nur, dass er formal portabel ist? Das entscheidet der Owner, und davon hängt der Pfad zu `PASS WITH CONDITIONS` ab.
- Lädt ein Agent in einer echten Session mit vielen Skills den Skill überhaupt, statt direkt zu antworten (etwa auf „Kannst du dir das Konzept mal anschauen?“)? Der Routing-Test war eine Zwangswahl unter 7 Beschreibungen mit Anfragen, die der Entwickler selbst formuliert hat.
- Wie verhält sich der Skill bei realen, großen Spezifikationen? Die Evalfälle haben 600–1.800 Wörter.
- Wie groß sind Wartezeit und Kosten pro Review? Das ist nicht gemessen; superpowers hat einen ähnlichen Schritt wegen etwa 25 Minuten Overhead entfernt.
- `quick` ist ungetestet, weil kein Fall es angefordert hat.