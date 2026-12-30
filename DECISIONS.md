# Decisions

## Recommendation
| Phase | Stores | System |
|---|---|---|
| 1 | 5 to about 100 | Zoho CRM Professional for the central team, MyOperator for calls and WhatsApp; stores get tasks on WhatsApp |
| 2 | About 100 to 1,000 | Own database and web app, with calling and WhatsApp still rented |

**Why change:** stores will need their own login (own-store view, masked numbers, automatic reassignment). At Rs 1,400 per store per month, that stops being cheap. An own system costs about Rs 1.4 to 2.7 lakh a month (hosting plus the build spread over 3 years), which equals 100 to 190 Zoho logins. Start building at about 50 stores and switch by about 100. Use the same field names and IDs from day one so data moves easily.

## Options compared
| Option | Good | Problem | Decision |
|---|---|---|---|
| Google Sheets | Free, familiar | Weak access control, no routing | Demo only |
| Airtable Team | Quick to build | 50,000 records per base | Rejected |
| Zoho CRM Professional | Ready-made, priced in rupees | Cost grows with each login | Phase 1 |
| Custom from day one | Fits exactly | Slow; rules are not proven yet | Phase 2 |

## How Zoho Professional covers the design
| Need | Zoho feature |
|---|---|
| One contact per phone number | Unique phone field, duplicate merge |
| Ticket | Cases module |
| Routing by type | Assignment rules |
| Late tickets | Time-based workflow actions |
| Category details and access | Custom modules and profiles |
| Export control | Export permission in profiles, audit log |
| Washerman search | Saved view per store |

Check these in a free trial before buying.

## The numbers
| | 5 stores | 1,000 stores |
|---|---|---|
| Tickets per day | 75 | 15,000 |
| Airtable Team is full after (tickets alone) | About 22 months | About 3 days |
| Zoho Professional, one login per store | Rs 7,000/month | Rs 14 lakh/month |

## Phase 1 monthly cost at 5 stores
| Item | Working | Rs/month | Basis |
|---|---|---|---|
| Zoho CRM Professional | 6 users x 1,400 | 8,400 | Zoho pricing page, yearly billing |
| MyOperator SUV: calls, key menu, WhatsApp, CRM link | Up to 10 users | 15,000 | MyOperator pricing page, yearly billing |
| WhatsApp messages (Meta charges) | (2,250 tickets x 4 - 1,000 free) x 0.13 | 1,040 | Rate from MyOperator page |
| **Total before GST** | | **About 24,500** | |
| **With 18% GST** | | **About 28,800** | |

Setup work is extra: allow Rs 50,000 to 1 lakh (assumption).

A cheaper calling plan (MyOperator Sedan, Rs 5,000) has no CRM link, so every call would be typed in by hand. Not recommended.

## Phase 2 cost
| Item | Estimate | Basis |
|---|---|---|
| Build | Rs 15 to 25 lakh, once | Assumption, get 3 quotes |
| Hosting and support | Rs 1 to 2 lakh/month | Assumption |
| WhatsApp messages at 1,000 stores | About Rs 2.3 lakh/month | 18 lakh messages x 0.13 |
| Calling | Depends on minutes and users | Get a quote |

These are rough figures for direction only.

## Rollout
Set up and clean old contacts (4 weeks), pilot in 1 store (4 weeks), then the other 4 stores (4 weeks). Each new store joins on opening day.

## Price sources, checked 30 December 2026
- Zoho CRM prices: https://www.zoho.com/crm/zohocrm-pricing.html
- Zoho CRM features by edition: https://www.zoho.com/crm/complete-feature-list.html
- MyOperator: https://myoperator.com/pricing
- WhatsApp charging rules: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
- Airtable: https://airtable.com/pricing and https://support.airtable.com/docs/airtable-plans
