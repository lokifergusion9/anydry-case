# Design

## Principles
1. Every call or message becomes a ticket, or joins one that is already open.
2. A person is stored once, but can have many roles and many tickets.
3. Route by type first, then by location.
4. Every ticket has one owner, one deadline and a closing reason.

## Flow
```mermaid
flowchart TD
  S1[Main and store numbers] --> T
  S2[WhatsApp] --> T
  S3[Meta and Google ads] --> T
  S4[Franchise portals] --> T
  S5[Walk-ins: store QR or short form] --> T
  T[Create ticket] --> M{Phone already known?}
  M -- yes --> C[Attach to contact]
  M -- no --> N[Create contact]
  C --> K{Type clear?}
  N --> K
  K -- no --> H[Human check, 15 min] --> R
  K -- yes --> R{Route by type}
  R -- pickup --> Q1[Nearest store]
  R -- complaint --> Q2[Central support + store]
  R -- franchise --> Q3[Franchise sales]
  R -- job --> Q4[HR]
  R -- vendor --> Q5[Procurement]
  R -- RWA --> Q6[Partnerships]
  Q1 & Q2 & Q3 & Q4 & Q5 & Q6 --> D{Done before deadline?}
  D -- no --> E[Escalate] --> D
  D -- yes --> X[Close with reason]
  X -- replies within 7 days --> O[Reopen, same owner]
```

## Classification: cheapest check first
| Step | Check | Example |
|---|---|---|
| 1 | Source | Franchise portal means franchise lead |
| 2 | Menu | "Press 1 for pickup", or a WhatsApp button |
| 3 | Open ticket | A reply from the same phone joins its open ticket |
| 4 | Keywords at first, AI later, on Hindi, English or Hinglish text | "kapde pe daag reh gaya" means complaint |
| 5 | Human | No clear match in steps 1 to 4 |

- Calls use a key menu (1 pickup, 2 complaint, 3 franchise, 4 job, 5 supplier). Anyone who presses nothing reaches a person, who picks the type from a list.
- If a message has two requests, the person checking it creates two tickets. Handle the complaint first.
- A known role is a hint, never the answer. An existing customer may be asking about a franchise.
- Each human correction is saved and used to improve step 4.

## Routing and deadlines
| Type | Owner | First response | Close within | If late |
|---|---|---|---|---|
| Pickup | Nearest open store | 15 min | Same day | Central support calls the store, then the area manager |
| Complaint | Central support, with store tagged | 30 min | 48 hours | Area manager, then founder |
| Franchise lead | Franchise sales | 1 hour | Decision in 30 days | Sales head, then founder |
| Job applicant | HR | 24 hours | 7 days | HR head |
| Vendor | Procurement | 48 hours | 7 days | Operations head |
| RWA contact | Partnerships | 24 hours | 14 days | Operations head |

Deadlines run during working hours (9 am to 9 pm). At night, an automatic reply gives the ticket number.

**Why complaints go to central support:** a store should not be the only judge of a complaint about itself.

## Closing
A ticket needs a closing reason: done, not interested, not eligible, duplicate, spam or no response after 3 attempts. A complaint closes only after the customer confirms, or after 3 unanswered follow-ups.

## Real-world cases
| Case | What happens |
|---|---|
| Missed call | Ticket created, WhatsApp sent, callback queued |
| Walk-in | Customer scans a QR code, or staff enter phone and type |
| Customer has no nearby store | Tag as "area not served"; use it to plan new stores |
| Store ignores a pickup | Central support calls the store after 15 minutes; automatic reassignment comes later |
| Employee leaves | Login closed and open tickets reassigned the same day |
| Message does not match anything | Goes to the human queue |

## Worked example: six messages in one hour
| # | Message | Type | Goes to | How it is stored | Closed when |
|---|---|---|---|---|---|
| 1 | "Pickup chahiye, Sector 45" | Pickup | Store nearest Sector 45 | New contact, role customer | Garments collected |
| 2 | "Please collect 3 suits" from a known number | Pickup | Nearest store to the customer | Ticket added to existing contact | Garments collected |
| 3 | "Shirt pe daag reh gaya" | Complaint | Central support, store tagged | Ticket linked to contact and store | Customer confirms |
| 4 | "Want to open a franchise in Noida" | Franchise | Franchise sales | Role franchise lead, with city and budget | Signed or rejected |
| 5 | "Washerman hoon, 6 saal ka kaam" | Job | HR | Role applicant: skill, experience, area | Hired, or kept in talent pool |
| 6 | "We supply hangers and covers" | Vendor | Procurement | Role vendor, with product and price | Listed or rejected |

**Result:** six tickets, five owners (the two pickups may go to one store or two), and at most six contacts.

## Finding 10 washermen in under five minutes
1. Choose the store.
2. Filter: role applicant, skill washerman, experience 2+ years, not blocked, not hired.
3. Set distance to 5 km. Widen to 10 km, then 15 km, if there are fewer than 10.
4. Sort by availability, then distance, then experience.
5. Send the top results one approved WhatsApp message: "Are you available for work near Sector 45?"
6. Replies update their availability.

This works only if HR records skill, experience and area for **every** applicant, including those not hired.

In the first phase this is one saved view per store in the CRM: skill, experience and the list of areas near that store. At 1,000 stores the own system calculates the distance.

## Seeing what happened to every lead
One weekly report: enquiries by source and type, open and overdue tickets, and franchise leads by stage.

## What changes from 5 to 1,000 stores
The flow, categories and rules stay the same. Only these change:

| | 5 stores | 1,000 stores |
|---|---|---|
| Sorting | Menu, keywords and one person | AI reads free text; about 4 people check unclear ones |
| Late pickups | Support calls the store | Moves to the next nearest store automatically |
| Supervision | Founder | Area managers, each with their own stores |
| Store access | Tasks on WhatsApp | Own login, own store only, phone numbers masked |
| Tool | Zoho CRM | Own database and web app (from about 100 stores) |
