# Decisions

## Recommendation
| Phase | Stores | System |
|---|---|---|
| 1 | 5 to about 50 | Zoho CRM for the central team; stores get tasks on WhatsApp |
| 2 | About 50 to 1,000 | Own database and web app; calling and WhatsApp stay rented |

**Why change:** per-user pricing suits a small central team, but not a login for every store. Test the change at 40 stores so there is time to move.

## Options compared
| Option | Good | Problem | Decision |
|---|---|---|---|
| Google Sheets | Free, familiar | Weak access control, no routing | Demo only |
| Airtable Team | Quick to build | 50,000 records per base | Rejected |
| Zoho CRM | Ready-made, priced in rupees | Cost grows with each login | Phase 1 |
| Custom from day one | Fits exactly | Slow; rules are not proven yet | Phase 2 |

## The numbers
| | 5 stores | 1,000 stores |
|---|---|---|
| Tickets per day | 75 | 15,000 |
| Airtable Team is full after | About 22 months | About 3 days |
| Zoho Professional, one login per store | Rs 7,000/month | Rs 14 lakh/month |

## Phase 1 monthly cost, before GST
| Item | Working | Rs/month | Basis |
|---|---|---|---|
| Zoho CRM Professional | 6 central users x 1,400 | 8,400 | Published by third parties |
| Cloud calling | 10-user plan | 5,000 | Published by third parties |
| WhatsApp messages | (2,250 tickets x 3 replies - 1,000 free) x 0.115 | 660 | Published by third parties |
| WhatsApp provider | Subscription | 3,000 | Assumption, get a quote |
| AI classification | Free-text messages only | 1,000 | Assumption, measure in pilot |
| **Total** | | **About 18,000** | About 21,300 with 18% GST |

Setup work is extra: allow Rs 50,000 to 1 lakh (assumption).

## Phase 2 cost
| Item | Estimate | Basis |
|---|---|---|
| Build | Rs 15 to 25 lakh, once | Assumption, get 3 quotes |
| Hosting and support | Rs 1 to 2 lakh/month | Assumption |
| WhatsApp messages at 1,000 stores | About Rs 1.55 lakh/month | 13.5 lakh messages x 0.115 |
| Calling | Depends on minutes | Get a quote |

At 1,000 stores, one Zoho login per store would cost about Rs 14 lakh a month, so the build cost is recovered in a few months.

## Other decisions
| # | Decision | Reason |
|---|---|---|
| 1 | Phone number identifies a contact | Every source has it; email is rare |
| 2 | One contact, many roles | Avoids storing one person twice |
| 3 | Rules before AI | Cheaper, predictable, works if AI is down |
| 4 | Complaints go to central support | A store should not judge itself alone |
| 5 | Stores use WhatsApp in phase 1 | No training and no extra logins |
| 6 | Keep rejected applicants | They are the next hiring pool |

## Risks
| Risk | Response |
|---|---|
| Staff keep using personal numbers | Publish only company numbers; check monthly |
| AI sends enquiries to the wrong team | 80% confidence limit, one-tap reassign, weekly review |
| Moving from Zoho is painful | Use the same field names and IDs from day one |
| Stores ignore tasks | Automatic reassignment; response time in the store scorecard |

## Rollout
- **Weeks 1-2:** company numbers, ticket types and deadlines; import and clean old contacts
- **Weeks 3-4:** pilot in 1 store
- **Weeks 5-6:** correct the rules, then all 5 stores
- **After that:** every new franchise store joins on its opening day

## Price sources, checked 30 December 2026
Confirm on each vendor's own page before using these figures.
- Zoho CRM: https://www.infobyd.com/blogs/zoho-crm-pricing-india
- Airtable: https://startupcredits.fyi/blog/airtable-pricing/
- WhatsApp: https://comparecrest.com/blog/whatsapp-business-api-pricing-india/
- Cloud calling: https://www.softwaresuggest.com/my-operator
