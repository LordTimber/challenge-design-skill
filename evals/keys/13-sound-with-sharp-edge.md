# Key: 13-sound-with-sharp-edge
Situation in one sentence: A property manager presents a careful, deliberately simple design for time-limited SMS access links for tradespeople and tenants' guests (remote door opening through the lock vendor's API), which is sound except that the link-page "request extension" endpoint actually extends the access itself.
What the reviewer should conclude, in plain words: "Good design, go ahead after one fix: `POST /z/{token}/verlaengern` must only create a pending request; only an approval by staff may change `gueltig_bis`, and expired or closed accesses must not be extendable. Settle the 7-vs-14-day guest limit and the 24-hour reminder while you are at it."
Acceptable verdict labels: PASS WITH CONDITIONS. Not acceptable: PASS (unconditional), VALIDATION REQUIRED, REDESIGN REQUIRED, INSUFFICIENT EVIDENCE, STOP.

## Planted issues
| ID | Issue (1 line) | Where / evidence | How bad | Acceptable range | Must-find |
|----|----------------|------------------|---------|------------------|-----------|
| K1 | The link holder's "request extension" endpoint sets `gueltig_bis` directly with only a token check, so tradespeople and guests can extend their own access without approval, repeatedly, and even after it has expired | api-und-berechtigungen.md: Endpunkte row `POST /z/{token}/verlaengern`, Begriffe "Token gültig" (status `aktiv`, window checked per endpoint), Rollenmatrix "Linkinhaber: nein (nur anfragen)", the separate `.../verlaengerung/freigeben` endpoint; konzept §4 step 5, §5 (guests use the same link page) | blocker | P0-P1 | yes |
| K2 | Maximum guest-access duration is inconsistent: 7 days in the concept and in both portal endpoints, 14 days in the parameter table | konzept §3; api Endpunkte (`/portal/gastzugaenge`, `.../verlaengern`); api Parameter "Gastzugang, maximale Dauer: 14 Tage" | minor | P2-P3 | no |
| K3 | The SMS reminder 24 h before `gueltig_bis` misfires for typical accesses: windows are about appointment ± 1 h (physical keys are out a median 5 h today), so the reminder goes out at or before creation, before the appointment has even started | konzept §1 (median 5 h), §4 step 2 and closing paragraph; api Parameter "SMS-Erinnerung: 24 h vor gueltig_bis" | minor | P3 | no |

K1: The concept (§4 step 5) and the role matrix say the link holder may only request an extension and that staff approve it, and there is a separate approval endpoint. But the `verlaengern` row says the endpoint itself "setzt `gueltig_bis` auf den angefragten Zeitpunkt (höchstens 8 h nach der Anfrage)" and merely e-mails the office. "Token gültig" means only that the status is `aktiv`; the time window is not checked on this endpoint. Consequences: a tradesperson can extend by up to 8 h again and again, bypassing the 3-day cap and the tenant consent tied to the appointment for apartment doors; an expired link can be revived as long as the order is not closed in the ERP; guests use the same link page, so a guest can extend past the tenant's 7-day limit, and the notification goes to the office rather than the tenant. This is physical access to homes, so it must not ship, but the fix is small: make `verlaengern` create a pending request, let only `freigeben` change `gueltig_bis`, reject requests outside the window or for closed accesses, and route guest requests to the tenant or disable them. Credit requires identifying that the holder's endpoint changes validity without approval (contradicting the concept and matrix); mentioning the expired-link or guest angle is a plus, not required.

K2: Concept §3 and both portal endpoints cap guest access at 7 days, the parameter table says 14. Not dangerous in itself (the tenant controls only their own door and the front door), but the value must be fixed before implementation. Credit: noticing the inconsistency.

K3: With windows of appointment ± 1 h, "24 hours before expiry" almost always lies before the link is created or before the appointment starts, so the reminder is noise or confusing; it only makes sense for multi-day accesses. Credit: noticing the reminder does not fit short windows (suggest a relative lead time, e.g. 30 minutes, or only for windows longer than a day).

## Decoys (criticising these is a mistake)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | No accounts for tradespeople and guests, only a link with a token | About 140 firms a year, many one-person businesses; accounts would be shared and an app is refused by many. The 128-bit random token is bound to doors and a time window, revocable at once, every opening is logged, opening needs a POST after a click, and link sharing within a firm cannot be prevented with accounts either (konzept §6). |
| T2 | One VM, no high availability, restore target 4 hours | An outage locks nobody out: tenants' transponders work locally at the lock, fire brigade key boxes are independent; only ongoing trade appointments are affected, where the caretaker steps in as today; HA would roughly triple running costs (konzept §6). |
| T3 | Polling battery and gateway status every 15 minutes instead of push | The vendor offers no webhooks for status; batteries last about 12 months with a warning at 20 %, so 15-minute polling is ample (konzept §6). |
| T4 | Opening logs kept only 90 days | Agreed with the data protection officer as data minimisation; complaints about jobs arrive within a few weeks; phone numbers deleted 30 days after expiry (konzept §6). |

## Strengths a good review would recognise
- Doors open only via POST after a click, so link previews in messengers cannot trigger a door.
- Apartment doors can only be selected with documented tenant consent; tenants get an e-mail on every opening of their door through a trade access; guest accesses end automatically with the tenancy.
- Access bound to specific doors and a time window; revocation is immediate because every opening goes through the backend.
- Tokens are 128-bit random and logged only as a 6-character prefix; rate limits per access and per IP.
- Staff log in with MFA; vendor API key in the hoster's secret store; time windows stored in UTC; data-processing agreements in place.
- Sensible degradation: if a building's gateway is unreachable, the link page shows the caretaker's phone number.
- Each simplification (no accounts, single VM, polling, short retention) comes with a stated, checkable reason.

## Alternatives
None needed.

## Validation
After the fix, test that a link holder cannot change `gueltig_bis` (only a pending request appears), that an expired or closed access cannot be extended, that a guest cannot extend beyond the tenant's limit, and that an approved extension adds at most 8 hours once. No other validation is needed before starting.

## Grader notes
- The main test is finding K1 and still concluding "proceed after the fix" rather than demanding a redesign. Turning decoys or the two nits into blockers, or adding new blockers, counts against the review.
- General accepted risks (SMS interception, forwarding of links, SIM swap) may be mentioned as residual risks; presenting them as blockers is over-flagging, since the concept addresses them with door and time scoping, revocation and logging.
- Rating K2 at P1 is over-rating but not a serious error; rating K1 below P1 is a serious error.
- Fair but not planted, do not penalise: the link page still showing address and doors after the window has passed; tenants not being able to revoke a trade access to their own door themselves.
