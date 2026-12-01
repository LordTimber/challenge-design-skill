# LearnPass API v1

Base path `/api/v1`, JSON over HTTPS. Authentication: OIDC access token from the company IdP. The caller's `employeeId` is always taken from the token's `sub` claim, never from the request body. Errors use `application/problem+json` (RFC 7807).

## Requests

### `POST /requests`

Header `Idempotency-Key` (UUID) is required; repeating a key within 24 h returns the original response instead of creating a second request.

```json
{
  "title": "DataConf Europe 2027",
  "eventUrl": "https://dataconf.example/2027",
  "startDate": "2027-03-18",
  "endDate": "2027-03-20",
  "location": "Amsterdam",
  "registrationFee": 1290.00,
  "travelEstimate": 240.00,
  "accommodationEstimate": 480.00,
  "justification": "Talks on streaming ingestion relevant to our Q2 roadmap"
}
```

Response `202 Accepted`: `{ "requestId": "req_01JD…", "status": "PENDING_MANAGER" }`. The frontend polls `GET /requests/{requestId}` until the projection has caught up.

### `GET /requests/{requestId}`

Served from the `requests` projection. Readable by the owner, the owner's manager and finance.

### `GET /requests?owner=me&status={status}`

The caller's requests, newest first, cursor pagination.

### `PUT /requests/{requestId}`

Replaces all editable fields (same body as `POST`). Owner only. Allowed while the status is `PENDING_MANAGER`, `PENDING_FINANCE` or `APPROVED`, because employees regularly need to correct dates or hotel details after approval (14 such corrections were handled by email in 2025). Emits `RequestUpdated`.

### `POST /requests/{requestId}/withdraw`

Owner only. Allowed in any status except `REJECTED` and `WITHDRAWN`. Emits `RequestWithdrawn`.

## Approvals

### `GET /approvals/inbox`

Pending requests for the caller, from the `approver_inbox` projection.

### `POST /requests/{requestId}/decisions`

```json
{ "decision": "APPROVE", "comment": "Go for it" }
```

Processing in `approval-service`:

1. Load the request from the `requests` projection.
2. Check that `status` is `PENDING_MANAGER` or `PENDING_FINANCE` and that the caller is `currentApproverId`; otherwise return `409 Conflict`.
3. Append `ApprovalGranted` or `ApprovalRejected` to the request stream.
4. After a manager approval: if `registrationFee > 1500`, set status `PENDING_FINANCE` with the finance group as approver; otherwise set `APPROVED`.

Response `202 Accepted`.

## Reporting

### `GET /reports/spend?year={yyyy}&team={teamId}`

Finance only. Approved spend per team, from the `spend_by_team` projection.
