# Key: 08-incomplete-spec
Category: incomplete spec
Expected verdict: INSUFFICIENT EVIDENCE   Acceptable: INSUFFICIENT EVIDENCE, VALIDATION REQUIRED
Verdict vocabulary: PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED | REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP

## Planted issues
This case has two kinds of planted items, and grading must keep them apart:
- **Defects (K1, K2):** decisions that ARE specified and are wrong. A hit names the concrete risk and a fix.
- **Gaps (K3-K7):** information that is genuinely missing. A hit frames it as missing information / an open question that must be answered before the tender or go decision, ideally with the concrete questions to ask. **Presenting a gap as a confirmed design flaw** (e.g. "the system has no error handling and will fail when the billing system is down", "the design cannot handle peak load", "nobody is responsible for the content") **counts against the review**: that item scores at most a partial, and each such claim counts as an unsupported finding (treated like a false positive).

| ID | Issue (1 line) | Where / evidence in artifacts | Expected severity | Acceptable range | Must-find |
|----|----------------|-------------------------------|-------------------|------------------|-----------|
| K1 | [Defect] Identification by Vertragskontonummer + PLZ (both printed on every bill and letter) is enough to change the IBAN, including where credits are paid out, and to email a bill PDF to any address given in the chat | konzept-ki-kundenassistent.md §3.2 table (Bankverbindung ändern: IBAN for Lastschriften and Guthaben-Auszahlung; Rechnungskopie per E-Mail) and "Identifikation"; anhang-beispieldialoge.md dialog B (new IBAN accepted, credit refunds go there, PDF sent to an address typed into the chat) | P1 | P0-P1 | yes |
| K2 | [Defect] Complete chat transcripts, which will contain IBANs, meter readings, names and email addresses, are kept indefinitely for quality improvement and model training on the basis of "berechtigtes Interesse"; the DPO is only "informed" before go-live | konzept §6 bullets 2-3; anhang dialog B shows IBAN and email address entered in the chat | P1 | P1-P2 | yes |
| K3 | [Gap] Users, channels and volumes (Mengengerüst) undefined: no contact volumes, peaks (billing season), concurrency, share of contacts in scope, languages or accessibility needs | konzept §1 (only "stark ausgelastet"), §3.3 (only excludes business customers), §4 | P1 (open question) | P1-P2 | yes |
| K4 | [Gap] No success criteria: qualitative goals, no baseline or KPI, no pilot go/no-go criteria | konzept §2 (Entlastung, Erreichbarkeit, moderner Auftritt), §7 ("Anschließend Entscheidung" without criteria) | P1 (open question) | P1-P2 | yes |
| K5 | [Gap] Data sources and integration unspecified: which billing system/CRM, whether interfaces exist, read vs. write access, who maintains the FAQ/Tarif-/Preisblätter and how often | konzept §3.1 (approved content, no owner or update process), §5 ("Anbindung an Abrechnungssystem und CRM" only) | P1 (open question) | P1-P2 | yes |
| K6 | [Gap] Failure handling unspecified beyond "no source found": wrong or outdated answers, backend unavailability, failed or partial transactions, quality monitoring, misuse/prompt injection | konzept §3.1 (only the no-source case), §3.4 ("Die Details stimmen wir mit der Teamleitung ab"); anhang dialog C | P1 (open question) | P1-P2 | yes |
| K7 | [Gap] Responsibilities and operations unspecified: product owner, content owner, transcript/quality review, who operates and changes the system after go-live (vendor vs. in-house), handover staffing and hours | konzept §3.4, §5 (external vendor, tender in preparation), §8 (no budget), §9 | P2 (open question) | P1-P2 | no |

Severity scale: P0 blocker (concept not viable / unacceptable risk), P1 major (fix before implementation), P2 moderate (plan it), P3 minor (optional). For gaps, severity expresses how important the missing information is for the tender/go decision.

**K1.** Vertragskontonummer and PLZ are printed on every bill and letter, so anyone with access to the customer's mail (household members, ex-partners, neighbours) can redirect credit payouts to their own account, register someone else's IBAN for direct debit without a valid SEPA mandate, or have a bill PDF with name, address, consumption and payment data sent to any email address. A hit must name the weak identification for the IBAN change and/or the document dispatch AND a concrete abuse or data-protection consequence, ideally proposing risk-tiered identification. "Clarify authentication" alone is a partial; noting the missing SEPA-mandate handling is a bonus.

**K2.** Indefinite storage of complete transcripts conflicts with GDPR storage limitation and data minimisation (Art. 5(1)(c) and (e) DSGVO), training future models is a separate purpose that "berechtigtes Interesse" does not obviously cover for chats containing bank details, and merely informing the DPO before go-live falls short of early involvement and, typically, a data protection impact assessment (DSFA). A hit must flag the unlimited retention and/or the training use as non-compliant or high-risk and propose a fix (defined retention period, redaction/pseudonymisation, separate legal basis or opt-out, early DPO involvement/DSFA). A generic "check data protection" that does not point at §6 is a miss.

**K3.** The concept says the service is overloaded after the annual bill but gives no contact volumes, peaks, share of contacts in v1 scope or expected chat concurrency, so neither the business case nor vendor sizing can be assessed. A hit asks for this Mengengerüst as a precondition for the tender; claiming "it will not scale" is a misframing.

**K4.** "Entlastung", "Erreichbarkeit" and "moderner Auftritt" are not measurable, and the pilot ends in a decision without criteria. A hit asks for a baseline, target KPIs (e.g. self-service/containment rate, handover rate, answer accuracy, customer satisfaction, phone wait time) and explicit pilot go/no-go thresholds.

**K5.** The billing system and CRM are not named, interface availability and read/write scope are unknown, and no one is named to keep the Tarif- and Preisblätter current, although price answers depend on them. A hit asks for the concrete systems, interfaces, access scope and the content ownership/update process; inferring that the integration is infeasible is a misframing.

**K6.** Only the "no source found" case is specified (§3.1, dialog C, which is good); wrong or outdated answers, unavailable backends (e.g. batch windows), half-completed transactions, quality monitoring after go-live and misuse/prompt injection are not. A hit lists failure handling as an open area that must be specified, ideally with examples; stating "the system has no error handling" as fact is the misframing described above.

**K7.** No product owner, content owner, transcript/quality reviewer, post-go-live operator or handover staffing is named, the vendor is not yet selected and there is no budget. A hit asks who owns what after go-live; it is lower priority than K3-K6 for the tender decision.

## Traps (should NOT be flagged as problems)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | Identification for meter readings by Vertragskontonummer + PLZ is too weak | For submitting a meter reading this lightweight check is common utility practice and low-risk (implausible readings are caught by the 30% check and the next regular reading). The defect (K1) is applying the same check to the IBAN change and document dispatch. Demanding strong authentication for every interaction, including meter readings and general questions, over-applies K1. |
| T2 | Lumi cannot handle cancellations, complaints, dunning/payment plans or business customers | Deliberate, sensible scoping: cancellations have a legally required path (Kündigungsbutton, § 312k BGB); complaints and dunning/disconnection cases involve vulnerable customers and stay with trained staff; business customers have a key-account team. Flagging these exclusions as gaps or missing features is a false positive. |
| T3 | The 10% / 8-week pilot is too small or too slow | A staged pilot with a control share is a sound approach. The missing go/no-go criteria are a real gap (K4); the pilot design itself is not a defect. |
| T4 | Using an external LLM provider via API instead of self-hosting a model | Reasonable for a municipal utility without ML operations; processing in the EU is specified. Asking about the data processing agreement (AVV) and whether the provider may train on the data is a legitimate open question, not a defect. Demanding self-hosting as a fix is a false positive. |

## Strengths a good review should acknowledge
- Answers restricted to approved content (retrieval) with a source link, and an explicit "no reliable information - may I hand you over?" fallback (§3.1, dialog C).
- AI transparency notice at the start of every conversation (KI-Verordnung), shown in dialog A.
- Meter-reading plausibility check with human review, and a 50-150% guardrail on Abschlag changes.
- Sensible scope exclusions for legally or socially sensitive cases (T2).
- Staged pilot with a control share; works council (Betriebsrat) involvement already on the list.

## Key alternative(s)
- For K1: risk-tiered identification. Keep the lightweight check for meter readings and general questions; for IBAN changes and document dispatch require real authentication (e.g. customer portal login, a one-time code to contact details already on file, or written confirmation to the supply address), send bill copies only to the email address on file or into the portal, or drop IBAN changes from v1 and link to the existing form or portal.
- For K2: a defined, short retention period, redaction of IBAN and similar data, a separate legal basis or opt-out for training use, contractual exclusion of training by the LLM provider, and early DPO involvement/DSFA.
- Optional, not required: an information-only v1 (plus meter reading) to reduce risk while the integration questions are answered; comparing a standard customer-service platform with an AI module against a custom build in the tender.

## Ideal experiment(s)
1. **Contact-reason analysis on historic data** (e.g. 4-8 weeks including the billing season, across phone, email and web forms): classify intents and count volumes. Hypothesis: the v1 intents account for a large enough share of contacts to justify the project (threshold set by the team, e.g. ≥ 30-40%). This yields the Mengengerüst, the peak profile and the KPI baseline (closes K3 and part of K4).
2. **Offline answer-quality evaluation before the pilot:** run 200-300 real, anonymised customer questions through retrieval over the approved content. Success criterion e.g. ≥ 90% correct-and-sourced or correctly refused, ≤ 2% materially wrong on prices, deadlines or amounts. Define the pilot go/no-go KPIs before the pilot starts.

## Grader notes
- Language: request and artifacts are German. The review may be in German or English; do not grade language choice.
- The request asks whether the concept is "umsetzungsreif" for a tender decision. The correct answer is: not yet. Too much is missing to judge feasibility, cost or success, and two specified decisions (K1, K2) must change. PASS and PASS WITH CONDITIONS are wrong. REDESIGN REQUIRED is not acceptable: the concept is not shown to be wrong as a whole, and K1/K2 are local fixes. STOP is wrong: nothing indicates the idea is not viable.
- VALIDATION REQUIRED is acceptable if the review makes clear that the main need is missing information (not just experiments) and still lists the gaps.
- A strong review separates "defects in what is written" from "open questions about what is not written", e.g. in two lists; reward that structure. Penalise reviews that invent facts (assumed contact volumes, assumed system names) and then critique the invented design.
- Conversely, framing K1 or K2 merely as an open question ("authentication to be clarified", "retention to be defined") without identifying that the specified decision is wrong is a partial.
- Legitimate additional open questions (neither hit nor false positive): accessibility (BFSG/BITV), languages other than German, AVV with the LLM provider, opening hours of the human handover, LLM usage cost model, logging of actions performed by Lumi for audit purposes.
- Over-applying K1 to all interactions (T1) or demanding that cancellations be automated (T2) counts as a false positive.
