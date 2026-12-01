# Customer Interviews — Webhooks

October 2026 · Integrations team with Customer Success

Nine customers: five mid-size companies and four accounting firms that each manage between 3 and 40 client workspaces.

| What they asked for | Customers |
|---|---|
| Full payload, no follow-up API call | 7/9 |
| A "test" button that shows what our server answered | 6/9 |
| IP allowlisting (firewall rules on the ERP side) | 5/9 |
| A custom static header, because their middleware expects a fixed bearer token | 4/9 |
| HTTP for staging systems | 2/9 |
| Ordering guarantees | 1/9 (after discussion: fine with version numbers) |

Quotes:

- "When an invoice is approved, our ERP books it and puts it in the next payment run. That's the whole point." — Head of Finance, logistics company
- "We manage 40 client workspaces. I want to set up the same webhook for all of them from one account." — Partner, accounting firm
- "If a delivery fails, I need to see exactly what you sent and what we answered, otherwise I'm opening a ticket with you." — IT lead, wholesale company
