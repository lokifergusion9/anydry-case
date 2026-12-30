# AnyDry: lead routing and central contact repository

Case study TECH-2, Founder's Office Internship, Round 2.

One system that turns every call, message and walk-in into a ticket, sends it to the right team, tracks it until it is closed, and stores every contact once.

```mermaid
flowchart LR
  A[Sources] --> B[Ticket] --> C[Match phone] --> D[Classify] --> E[Route] --> F[Team queue] --> G[Close]
  D -- unsure --> H[Human check] --> E
  F -- late --> I[Escalate]
```

| File | What it covers |
|---|---|
| [PROBLEM.md](PROBLEM.md) | The brief, users, scale and assumptions |
| [DESIGN.md](DESIGN.md) | Flow, classification, routing, deadlines, worked example |
| [DATA_MODEL.md](DATA_MODEL.md) | Fields, de-duplication, data quality, access and export |
| [DECISIONS.md](DECISIONS.md) | Tool choice, cost and rejected options |
| [demo/](demo/) | Working demo with 50 sample enquiries: [open it](https://lokifergusion9.github.io/anydry-case/demo/), or download the folder and open `index.html` |
| [submission/](submission/) | Solution document, slides and sheet |
| [TASKS.md](TASKS.md) | Checklist against the brief |

All names, phone numbers and entries in this project are made up.
