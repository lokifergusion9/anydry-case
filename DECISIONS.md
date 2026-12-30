# Decisions

## Recommendation
| Phase | Stores | System |
|---|---|---|
| 1 | 5 to about 50 | Zoho CRM for the central team; stores get tasks on WhatsApp |
| 2 | Beyond about 50 | Review: own database and web app, with calling and WhatsApp still rented |

**Why change:** per-user pricing suits a small central team, but not a login for every store. Phase 2 is a direction, not a commitment. Decide at about 40 stores, using real ticket numbers.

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
| **Total** | | **About 17,000** | About 20,100 with 18% GST |

Setup work is extra: allow Rs 50,000 to 1 lakh (assumption).

## Phase 2 cost
| Item | Estimate | Basis |
|---|---|---|
| Build | Rs 15 to 25 lakh, once | Assumption, get 3 quotes |
| Hosting and support | Rs 1 to 2 lakh/month | Assumption |
| WhatsApp messages at 1,000 stores | About Rs 1.55 lakh/month | 13.5 lakh messages x 0.115 |
| Calling | Depends on minutes | Get a quote |

At 1,000 stores, one Zoho login per store would cost about Rs 14 lakh a month, so building becomes worth it well before that. These are rough figures for direction only.

## Other decisions
| # | Decision | Reason |
|---|---|---|
| 1 | Phone number identifies a contact | Every source has it; email is rare |
| 2 | One contact, many roles | Avoids storing one person twice |
| 3 | Menu and keywords first, AI later | Cheaper and predictable; the pilot gives real messages to test AI on |
| 4 | Complaints go to central support | A store should not judge itself alone |
| 5 | Stores use WhatsApp in phase 1 | No training and no extra logins |
| 6 | Keep rejected applicants | They are the next hiring pool |

## Risks
| Risk | Response |
|---|---|
| Staff keep using personal numbers | Publish only company numbers; check monthly |
| Enquiries go to the wrong team | Easy reassign, weekly review of mistakes |
| Moving from Zoho is painful | Use the same field names and IDs from day one |
| Stores ignore tasks | Central support follows up; weekly response time shared with stores |

## Rollout
- **Weeks 1-2:** agree types, owners and deadlines; set up the CRM and company numbers
- **Weeks 3-4:** import and clean old contacts; train the central team
- **Weeks 5-8:** pilot in 1 store, fix what fails
- **Weeks 9-12:** add the other 4 stores
- **After that:** each new store joins on opening day

One intern can run this with support from the current team and the CRM vendor.

## Price sources, checked 30 December 2026
Confirm on each vendor's own page before using these figures.
- Zoho CRM: https://www.infobyd.com/blogs/zoho-crm-pricing-india
- Airtable: https://startupcredits.fyi/blog/airtable-pricing/
- WhatsApp: https://comparecrest.com/blog/whatsapp-business-api-pricing-india/
- Cloud calling: https://www.softwaresuggest.com/my-operator
