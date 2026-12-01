# HIP site sheet

Companion to the HIP plan v0.9. Figures from Operations (site survey, October 2026) and supplier quotes valid to 31 December 2026.

## 1. Sites

| Site | Code | Scale lanes | Tablets (incl. spare) | Connectivity at scale house |
|---|---|---|---|---|
| Ostervale (HQ, lab) | OST | 2 | 3 | Fibre |
| Marden (pilot) | MRD | 2 | 3 | Fixed wireless |
| Kettle Creek | KTC | 1 | 2 | LTE, weak near the bins |
| Hollis | HOL | 1 | 2 | LTE |
| Brannock | BRN | 1 | 2 | DSL |
| Tullow Flats | TUL | 2 | 3 | LTE |
| Ruskin | RSK | 1 | 2 | Satellite, high latency |
| Pell | PEL | 1 | 2 | LTE, frequent outages |
| Dunmore Siding | DUN | 1 | 2 | None; LTE at the site office 300 m away |
| **Total** | | **12** | **21** | |

At the three two-lane sites each lane runs independently, with its own indicator, tablet and slip printer; trucks complete both weighings on the same lane. All sites also take deliveries out of on-farm storage from February to June, at much lower volume than harvest.

Analyzers (separate capital project): one per site, in the sample room, shared by both lanes at two-lane sites.

## 2. Hardware choices

**Tablets.** Rugged Android tablets with a case and a three-year MDM licence cost about a third of an industrial scale-house terminal. MDM enforces device encryption and remote wipe. Each site keeps one hot spare: if a lane tablet fails, the operator swaps in the spare, logs in, and carries on; the app downloads the registers on first login. Once a ticket has synced nothing lives only on the tablet, and the indicator's printed ticket is the paper backup for any weight that had not synced yet.

**Indicator link.** All twelve indicators have a free RS-232 port. A serial-to-Bluetooth adapter avoids running cable across the scale deck; the adapter was tested on the Ostervale lane 1 indicator in October.

**Connectivity.** LTE routers with external antennas at Kettle Creek, Hollis, Tullow Flats, Pell and Dunmore Siding. Ruskin stays on satellite; the app does not need low latency.

## 3. Budget (first year)

| Item | Qty | Unit cost | Total |
|---|---|---|---|
| Rugged tablets incl. case and 3-year MDM licence | 21 | $1,150 | $24,150 |
| Serial-to-Bluetooth adapters | 12 | $180 | $2,160 |
| Thermal slip printers | 12 | $420 | $5,040 |
| LTE routers and antennas | 5 | $900 | $4,500 |
| Contract developer, Jan to Aug | 8 months | $14,000 | $112,000 |
| Cloud hosting, first year | 12 months | $650 | $7,800 |
| Training (operator overtime) | | | $9,000 |
| **Subtotal** | | | **$164,650** |
| Contingency 10% | | | $16,465 |
| **Total** | | | **$181,115** |

Not included: the NIR analyzers (separate capital project) and staff developer time (existing budget).
