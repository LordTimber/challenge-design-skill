**Verdict: not yet. The core shape is sound, but five gaps need decisions before sprint 1. They are design-doc work of a few days, not a rewrite, and there is a month to do it.**

The sound parts are local SDK evaluation over SSE, keeping rules away from browsers and the Android app, leaving entitlements out, and reusing the change-control module.

## Blockers to resolve before starting

1. **Start-up fails hard on one pod.** Every backend service exits if Flipside is unreachable for 10 seconds.
   - A single Flipside pod (restart, bad deploy, Postgres blip) puts every service into a crash loop.
   - A hospital lab's sample tracking then goes down because of a feature-flag service. That is worse than the problem the RFC solves.
   - On-prem is hit hardest, because a customer may restart services during a quarterly window with no one watching Flipside.
   - **Fix:** the SDK should start from a last-known-good snapshot on disk, or from bundled safe defaults. It should alert rather than exit, and should keep serving the last known state if the connection drops at runtime. The RFC also needs to say what a flag does when its state is unknown, and whether Flipside gets HA.

2. **R6 (validated flags) and R8 (off in under a minute) contradict each other, and R6 is under-specified.**
   - R8 needs an instant kill switch. R6 needs a change-control record and a second approver for validated flags. The RFC doesn't say whether turning a validated flag off in an incident is exempt, requires a record afterwards, or is not allowed.
   - `qa-approver` is a role inside the customer's Vialtrack tenant. Flipside admins are Vialtrack staff. It is unclear who the "second person" is, and in which system.
   - A change-control record belongs to one tenant, but a rule or percentage can affect many tenants. How does the check work then?
   - Percentage-by-user rollout on a validated workflow gives two users in the same lab different behavior. Validated flags probably should only be targetable per tenant, never per user. Say so explicitly.

3. **The on-prem story bypasses the customer's controls.**
   - Support edits flags through remote-support sessions. For a validated workflow that is the vendor changing the customer's behavior outside the customer's change control.
   - Who is the approver on an air-gapped install, and where does that install's audit log go?
   - Flags also need to line up with a quarterly release cadence. A flag referencing code the on-prem customer doesn't have yet must evaluate safely.

4. **The bucketing is hashed the same way for every flag.** `murmur3(subject_id) % 100` means the same users or tenants are always in the first 1%, 5% and 10% of every flag. The same early adopters absorb every risky rollout. **Fix:** salt the hash with the flag key. Also commit shared test vectors for Python, TypeScript, Kotlin and Go. Signed versus unsigned 32-bit arithmetic is a classic place for these implementations to disagree, and a mismatch would make the browser, API and app disagree on a user's flag state.

5. **The estimate omits real work.** Six engineer-weeks has to cover:
   - the Go server, a language nobody on the team currently uses, so the ownership and on-call burden isn't addressed
   - admin UI authentication and roles
   - the core API and BFF endpoints for evaluated flags (needed for Android and the browser)
   - the Android offline and cache behavior
   - SSE reconnect and resync
   - on-prem packaging
   
   Three weeks across two engineers is optimistic, and the 3-year cost table excludes maintenance. Consider Python or TypeScript for the server, or name an owner.

## Smaller gaps

- Android scanners are often used offline, such as in freezers and basements. Define the cached behavior and whether flags can change mid-workflow.
- R5 audits changes only. Auditors will also ask which flag state applied when a given sample record was processed. Consider recording flag state or version with relevant records.
- For GxP use, the `audit_log` table should be append-only or tamper-evident.
- Flags are booleans only, with no lifecycle or cleanup process (owner, expiry).
- SSE needs a versioned snapshot or catch-up on reconnect, or the R3 30-second guarantee can silently fail.

## Recommendation

Hold the start until the RFC is revised on points 1 to 3, which are real design decisions, and on the salting in point 4. Then re-scope the estimate under point 5. Items 1 and 2 would be painful to retrofit once SDKs and the audit data model exist.