# Data model

```mermaid
erDiagram
  CONTACT ||--|{ CONTACT_ROLE : has
  CONTACT ||--o{ TICKET : raises
  TICKET ||--o{ TICKET_EVENT : logs
  STORE ||--o{ TICKET : handles
  USER ||--o{ TICKET : owns
  STORE ||--o{ USER : employs
```

The role is separate from the contact because one person can be a customer, a franchise lead and an RWA secretary. Each contact also has one **primary category** for simple lists and reports.

## Contact: common fields
| Field | Required | Note |
|---|---|---|
| contact_id | Yes | Generated |
| name | Yes | "Unknown" allowed until first reply |
| phone | Yes | Unique, stored as +91XXXXXXXXXX |
| alternate_phone, email | No | |
| primary_category | Yes | One of the six below |
| area, pincode | Yes for customers and applicants | Used to find the nearest store |
| nearest_store | Yes, if area known | Calculated |
| first_source, created_at | Yes | Automatic |
| last_contacted_at | Yes | Automatic |
| consent, consent_date | Yes | Needed before promotional messages |
| status | Yes | Active, do not contact or blocked |

## Extra fields by category
| Category | Fields |
|---|---|
| Customer | Usual store, address, service preference, last order date |
| Job applicant | Skill, years of experience, expected pay, availability, interview result |
| Franchise lead | City, budget, has property, timeline, stage, lost reason |
| Vendor | Product, price, GST number, delivery area, rating |
| Employee | Role, store, joining date, leaving date, manager |
| RWA contact | Society, position, number of flats, permission status |

## Ticket
ticket_id, contact_id, type, source, message, store_id, owner_id, priority, status, created_at, respond_by, first_response_at, close_by, closed_at, close_reason, classified_by (rule, AI or human), confidence.

**Status:** New → Assigned → In progress → Waiting on contact → Closed, or Reopened.

**Ticket event:** every message, call, reassignment and status change, with who did it and when. Events cannot be edited.

## De-duplication
| Match | Action |
|---|---|
| Same phone after cleaning | Same contact; add the ticket and any new role |
| Same alternate phone or email | Suggest a merge |
| Similar name and same pincode | Suggest a merge |
| Same phone but different name | Keep one contact, flag as possible shared phone |
| Same person, same type, open ticket | Add to the open ticket |

- Clean phones first: `098765 43210`, `+91-9876543210` and `9876543210` are the same.
- Only an exact phone match is automatic. A human approves every other merge.
- Merges are logged and can be undone for 30 days.

## Data quality
1. Phone must have 10 digits and start with 6, 7, 8 or 9.
2. Category, skill, area and close reason come from lists, not free typing.
3. A ticket cannot close until the required fields for its type are filled.
4. Applicant availability older than 90 days is marked "recheck".
5. A weekly report lists missing fields and pending merges by owner.

## Access
| Role | Can see | Can edit | Phone number | Export |
|---|---|---|---|---|
| Founder / admin | Everything | Everything | Full | Yes, logged |
| Area manager | Stores in their area | Tickets in their area | Full | No |
| Central support | Customers and all tickets while sorting | Customer tickets | Full | No |
| Franchise sales | Franchise leads | Franchise leads | Full | Request |
| HR | Applicants and employees | Applicants and employees | Full | Request |
| Procurement | Vendors | Vendors | Full | Request |
| Partnerships | RWA contacts | RWA contacts | Full | Request |
| Store owner | Own store only | Own store tickets | Masked, call from app | No |
| Store staff | Own store's open tickets | Status only | Masked, call from app | No |
| Rider | Today's assigned pickups | Pickup status | Masked, call from app | No |

## Export control
1. Only admins can export. Others send a request with a reason, and an admin approves it.
2. Each file has a row limit, the requester's name and a log entry.
3. Viewing more than 100 contacts in an hour alerts the admin.
4. When someone leaves, access ends the same day.
5. Company numbers and the company WhatsApp account are mandatory.

Masking cannot stop someone from writing down a customer's number in person. The franchise agreement should also say that customer data belongs to AnyDry.

## Privacy
Collect only what is needed, record consent, honour "do not contact", and delete personal data on valid request. A lawyer should check this against India's data protection law (DPDP Act) before launch.
