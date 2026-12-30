"""Builds the case study sheet from the demo's data and rules (demo/data.js, demo/app.js).

Run on macOS:  python3 submission/source/make_sheet.py   (needs: pip install xlsxwriter)
"""
import json
import math
import pathlib
import subprocess

import xlsxwriter

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "submission" / "AnyDry_TECH2_sheet.xlsx"
JSC = "/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc"

# Run the demo's own rules, so the sheet and the demo always agree.
EXPORT = """
load("data.js"); load("app.js");
const snap = () => JSON.parse(JSON.stringify({contacts: [...db.contacts.values()], tickets: db.tickets}));
const base = snap();
const example = EXAMPLE.map(x => { const r = receive(x);
  return {x, ticket: r.ticket.id, type: r.ticket.type, owner: r.ticket.owner, due: r.ticket.due,
          contact: r.contact.id, known: r.known}; });
print(JSON.stringify({stores: STORES, areas: AREAS, entries: ENTRIES, example,
  contacts: base.contacts, tickets: base.tickets, cleaned: ENTRIES.map(e => cleanPhone(e[3]))}));
"""
D = json.loads(subprocess.run([JSC, "-e", EXPORT], cwd=ROOT / "demo", capture_output=True,
                              text=True, check=True).stdout)

CLOSE_WITHIN = {"Pickup": "Same day", "Complaint": "48 hours", "Franchise lead": "30 days",
                "Job applicant": "7 days", "Vendor": "7 days", "RWA contact": "14 days"}
TYPES = list(CLOSE_WITHIN)
SOURCES = ["WhatsApp", "Phone call", "Meta ads", "Google ads", "Franchise portal", "Walk-in"]
STATUSES = ["New", "Assigned", "In progress", "Waiting on contact", "Closed", "Reopened"]
REASONS = ["Done", "Not interested", "Not eligible", "Duplicate", "Spam", "No response after 3 attempts"]
SKILLS = ["Washerman", "Presser", "Rider", "Helper"]
AVAIL = ["Now", "In 7 days", "In 15 days", "In 30 days"]
stores = list(D["stores"])
areas = list(D["areas"])


def km(a, b):
    return math.hypot((a[0] - b[0]) * 111, (a[1] - b[1]) * 97.6)


wb = xlsxwriter.Workbook(OUT)
wb.set_properties({"title": "AnyDry case TECH-2: lead routing and contacts", "author": "Lokesh Kumar"})
H = wb.add_format({"bold": True, "bg_color": "#0B6E75", "font_color": "white", "border": 1, "valign": "top"})
C = wb.add_format({"border": 1, "valign": "top"})
W = wb.add_format({"border": 1, "valign": "top", "text_wrap": True})
T = wb.add_format({"border": 1, "valign": "top", "num_format": "@"})
N = wb.add_format({"border": 1, "valign": "top", "num_format": "0.0"})
IN = wb.add_format({"border": 2, "bg_color": "#FFF2CC", "bold": True, "align": "left"})
TITLE = wb.add_format({"bold": True, "font_size": 14})
BOLD = wb.add_format({"bold": True})
NOTE = wb.add_format({"italic": True, "font_color": "#5A6B7A"})


def sheet(name, headers, widths, row=0):
    ws = wb.add_worksheet(name)
    for i, w in enumerate(widths):
        ws.set_column(i, i, w)
    if headers:
        ws.write_row(row, 0, headers, H)
        ws.freeze_panes(row + 1, 0)
    return ws


def choose(ws, ref, items):
    ws.data_validation(ref, {"validate": "list", "source": items})


# ---------------------------------------------------------------- Read me
readme = sheet("Read me", None, [24, 90])
readme.write("A1", "AnyDry case TECH-2: lead routing and central contact repository", TITLE)
readme.write("A2", "By Lokesh Kumar. All names, phone numbers, stores and locations are made up.", NOTE)
tabs = [
    ("Six messages", "The worked example: where each message goes and how it is stored."),
    ("Washerman search", "Choose a store in the yellow cell. The list updates by itself."),
    ("Report", "How many enquiries came in, from where, and what happened to them."),
    ("Enquiries", "50 sample entries. Formulas clean each phone number and spot repeat contacts."),
    ("Contacts", "Each person once, with a main category and all roles."),
    ("Tickets", "One ticket per request: type, owner, deadline, status and closing reason."),
    ("Applicants", "Job applicants with skill, experience and area. Add a row and the search picks it up."),
    ("Role details", "Extra fields for franchise leads, vendors, RWA contacts and employees."),
    ("Stores and areas", "Store and area locations used to calculate distance."),
    ("Access", "Who can see and edit what, and how export is controlled."),
]
readme.write_row("A4", ["Tab", "What it shows"], H)
for i, (a, b) in enumerate(tabs):
    readme.write_row(4 + i, 0, [a, b], W)

# ---------------------------------------------------------------- Six messages
ex = sheet("Six messages", ["#", "Message", "Source", "From", "Type", "Goes to", "Reply within",
                            "How it is stored", "Ticket", "Closed when"],
           [4, 36, 13, 16, 15, 24, 13, 40, 8, 26])
CLOSED_WHEN = {"Pickup": "Garments collected", "Complaint": "Customer confirms",
               "Franchise lead": "Signed or rejected", "Job applicant": "Hired, or kept in talent pool",
               "Vendor": "Listed or rejected"}
STORED_AS = {"Pickup": "role Customer", "Complaint": "linked to the customer and the store",
             "Franchise lead": "role Franchise lead, with city and budget",
             "Job applicant": "role Job applicant: skill, experience, area",
             "Vendor": "role Vendor, with product"}
by_id = {c["id"]: c for c in D["contacts"]}
for i, e in enumerate(D["example"]):
    x = e["x"]
    goes = e["owner"]
    if e["type"] == "Complaint":
        goes += f" (store tagged: {by_id[e['contact']]['store']})"
    stored = f"{'Existing' if e['known'] else 'New'} contact {e['contact']}, {STORED_AS[e['type']]}"
    ex.write_row(i + 1, 0, [i + 1, x[5], x[1], x[2], e["type"], goes, e["due"], stored,
                            e["ticket"], CLOSED_WHEN[e["type"]]], W)
ex.write("B9", "Result: 6 tickets, 6 contacts (2 already known), no contact stored twice.", BOLD)

# ---------------------------------------------------------------- Washerman search (cells filled below)
ws_search = wb.add_worksheet("Washerman search")

# ---------------------------------------------------------------- Report
rp = wb.add_worksheet("Report")

# ---------------------------------------------------------------- Enquiries
en = sheet("Enquiries", ["#", "Time", "Source", "Name", "Phone as typed", "Digits", "Clean phone",
                         "Contact ID", "New or existing", "Message"],
           [5, 14, 16, 18, 18, 15, 17, 11, 17, 60])
cid_by_phone = {c["phone"]: c["id"] for c in D["contacts"]}
seen = set()
for i, (e, phone) in enumerate(zip(D["entries"], D["cleaned"])):
    r = i + 2
    time, source, name, raw, _area, msg = e[:6]
    digits = raw.replace(" ", "").replace("-", "").replace("+", "")
    en.write_row(r - 1, 0, [i + 1, time, source, name], C)
    en.write_string(r - 1, 4, raw, T)
    en.write_formula(r - 1, 5, f'=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(E{r}," ",""),"-",""),"+","")', C, digits)
    start = f'LEFT(RIGHT(F{r},10),1)'
    en.write_formula(r - 1, 6, (
        f'=IF(AND(OR(LEN(F{r})=10,AND(LEN(F{r})=11,LEFT(F{r},1)="0"),AND(LEN(F{r})=12,LEFT(F{r},2)="91")),'
        f'OR({start}="6",{start}="7",{start}="8",{start}="9")),"+91"&RIGHT(F{r},10),"CHECK")'), C, phone)
    en.write_formula(r - 1, 7, f'=IFERROR(INDEX(Contacts!$A$2:$A$300,MATCH(G{r},Contacts!$C$2:$C$300,0)),"NOT FOUND")',
                     C, cid_by_phone[phone])
    en.write_formula(r - 1, 8, f'=IF(SUMPRODUCT(($G$2:G{r}=G{r})*1)>1,"Existing contact","New contact")',
                     C, "Existing contact" if phone in seen else "New contact")
    seen.add(phone)
    en.write(r - 1, 9, msg, C)
en.autofilter(0, 0, len(D["entries"]), 9)

# ---------------------------------------------------------------- Contacts
ct = sheet("Contacts", ["contact_id", "name", "phone", "primary_category", "all_roles", "area",
                        "nearest_store", "first_source", "last_contacted_at", "consent", "status", "phone check"],
           [11, 22, 17, 17, 28, 14, 14, 16, 17, 10, 10, 12])
for i, c in enumerate(D["contacts"]):
    r = i + 2
    ct.write_row(i + 1, 0, [c["id"], c["name"]], C)
    ct.write_string(i + 1, 2, c["phone"], T)
    ct.write_row(i + 1, 3, [c["category"] or "Unclear", ", ".join(c["roles"]), c["area"], c["store"] or "",
                            c["source"], c["last"], "Pending", "Active"], C)
    ct.write_formula(i + 1, 11, (
        f'=IF(SUMPRODUCT(($C$2:$C$300=C{r})*1)>1,"DUPLICATE",'
        f'IF(AND(LEN(C{r})=13,LEFT(C{r},3)="+91"),"OK","CHECK"))'), C, "OK")
choose(ct, "D2:D300", TYPES[2:] + ["Customer", "Employee"])
choose(ct, "K2:K300", ["Active", "Do not contact", "Blocked"])
ct.autofilter(0, 0, len(D["contacts"]), 11)

# ---------------------------------------------------------------- Tickets
tk = sheet("Tickets", ["ticket_id", "created_at", "contact_id", "name", "source", "type", "classified_by",
                       "store", "owner", "reply_within", "close_within", "status", "close_reason",
                       "check", "messages"],
           [9, 13, 11, 22, 15, 15, 13, 13, 30, 12, 12, 13, 14, 15, 70])
for i, t in enumerate(D["tickets"]):
    r = i + 2
    closed = t["status"] == "Closed"
    status = "Closed" if closed else "Assigned"
    tk.write_row(i + 1, 0, [t["id"], t["time"], cid_by_phone[t["phone"]]], C)
    tk.write_formula(i + 1, 3, f'=IFERROR(INDEX(Contacts!$B$2:$B$300,MATCH(C{r},Contacts!$A$2:$A$300,0)),"")',
                     C, t["name"])
    tk.write_row(i + 1, 4, [t["source"], t["type"], t["by"], t["store"] or "", t["owner"], t["due"],
                            CLOSE_WITHIN[t["type"]], status, "Done" if closed else ""], C)
    tk.write_formula(i + 1, 13, f'=IF(AND(L{r}="Closed",M{r}=""),"Reason needed","")', C, "")
    tk.write(i + 1, 14, " / ".join(t["messages"]), C)
choose(tk, "F2:F300", TYPES)
choose(tk, "L2:L300", STATUSES)
choose(tk, "M2:M300", REASONS)
tk.autofilter(0, 0, len(D["tickets"]), 14)

# ---------------------------------------------------------------- Applicants
ap = sheet("Applicants", ["contact_id", "name", "phone", "skill", "experience_years", "area", "availability",
                          "hired", "status", "distance_km", "sort_key"],
           [11, 20, 17, 12, 16, 14, 13, 7, 10, 12, 16])
applicants = [c for c in D["contacts"] if "Job applicant" in c["roles"]]
S_STORE, S_EXP, S_KM = "Sector 45", 2, 5
matches = []
LAST = 200  # spare rows so that new applicants are searched too
for r in range(2, LAST + 1):
    c = applicants[r - 2] if r - 2 < len(applicants) else None
    dist, key = "", ""
    if c:
        x = c["extra"]
        ap.write_row(r - 1, 0, [c["id"], c["name"]], C)
        ap.write_string(r - 1, 2, c["phone"], T)
        ap.write_row(r - 1, 3, [x["skill"], x["exp"], c["area"], x["avail"], "No", "Active"], C)
        dist = km(D["areas"][c["area"]], D["stores"][S_STORE])
        if x["skill"] == "Washerman" and x["exp"] >= S_EXP and dist <= S_KM:
            key = AVAIL.index(x["avail"]) * 100000000 + math.floor(dist * 1000 + 0.5) * 100 \
                + (99 - x["exp"]) + r / 10000
            matches.append((key, c, dist))
    ap.write_formula(r - 1, 9, (
        f"=IF(F{r}=\"\",\"\",IFERROR(INDEX('Stores and areas'!$D$2:$H$40,MATCH(F{r},'Stores and areas'!$A$2:$A$40,0),"
        f"MATCH('Washerman search'!$B$3,'Stores and areas'!$D$1:$H$1,0)),\"\"))"), N, dist)
    ap.write_formula(r - 1, 10, (
        f"=IF(J{r}=\"\",\"\",IF(AND(D{r}=\"Washerman\",E{r}>='Washerman search'!$B$4,J{r}<='Washerman search'!$B$5,"
        f"H{r}<>\"Yes\",I{r}<>\"Blocked\",I{r}<>\"Do not contact\"),"
        f"(MATCH(G{r},{{\"Now\",\"In 7 days\",\"In 15 days\",\"In 30 days\"}},0)-1)*100000000+ROUND(J{r}*1000,0)*100+(99-E{r})+ROW()/10000,\"\"))"), C, key)
choose(ap, f"D2:D{LAST}", SKILLS)
choose(ap, f"F2:F{LAST}", areas)
choose(ap, f"G2:G{LAST}", AVAIL)
choose(ap, f"H2:H{LAST}", ["No", "Yes"])
choose(ap, f"I2:I{LAST}", ["Active", "Do not contact", "Blocked"])

# Washerman search tab
matches.sort()
for i, w in enumerate([8, 20, 18, 18, 14, 13, 13]):
    ws_search.set_column(i, i, w)
ws_search.write("A1", "Find experienced washermen near a store", TITLE)
ws_search.write("A2", "Change the yellow cells. Soonest available comes first, then nearest, then most experienced.", NOTE)
ws_search.write("A3", "Store", BOLD)
ws_search.write("B3", S_STORE, IN)
ws_search.write("A4", "Min. years", BOLD)
ws_search.write("B4", S_EXP, IN)
ws_search.write("A5", "Within km", BOLD)
ws_search.write("B5", S_KM, IN)
choose(ws_search, "B3", stores)
choose(ws_search, "B4", ["0", "2", "5"])
choose(ws_search, "B5", ["3", "5", "10", "15"])
ws_search.write("C3", "Found:", BOLD)
ws_search.write_formula("D3", f"=COUNT(Applicants!$K$2:$K${LAST})", BOLD, len(matches))
ws_search.write_formula("C4", '=IF(D3<10,"Fewer than 10: widen the distance","")', NOTE,
                        "Fewer than 10: widen the distance" if len(matches) < 10 else "")
ws_search.write_row("A7", ["#", "Name", "Phone", "Experience (years)", "Area", "Distance (km)", "Available"], H)
ws_search.write("H7", "key", NOTE)
ws_search.set_column("H:H", None, None, {"hidden": True})
for k in range(1, 26):
    r = 7 + k
    hit = matches[k - 1] if k <= len(matches) else None
    ws_search.write_formula(r - 1, 7, f'=IFERROR(SMALL(Applicants!$K$2:$K${LAST},{k}),"")', C, hit[0] if hit else "")
    ws_search.write_formula(r - 1, 0, f'=IF(H{r}="","",{k})', C, k if hit else "")
    cached = [hit[1]["name"], hit[1]["phone"], hit[1]["extra"]["exp"], hit[1]["area"], hit[2],
              hit[1]["extra"]["avail"]] if hit else [""] * 6
    for col, (letter, value) in enumerate(zip("BCEFJG", cached), start=1):
        ws_search.write_formula(r - 1, col, (
            f'=IF($H{r}="","",INDEX(Applicants!${letter}$2:${letter}${LAST},'
            f'MATCH($H{r},Applicants!$K$2:$K${LAST},0)))'), N if letter == "J" else C, value)

# ---------------------------------------------------------------- Report tab
for i, w in enumerate([20, 10, 10, 10]):
    rp.set_column(i, i, w)
rp.write("A1", "What came in and what happened to it", TITLE)
tickets = D["tickets"]


def block(top, label, items, column, field):
    rp.write_row(top, 0, [label, "Tickets", "Open", "Closed"], H)
    for j, item in enumerate(items):
        r = top + j + 2
        mine = [t for t in tickets if t[field] == item]
        closed = sum(t["status"] == "Closed" for t in mine)
        rp.write(r - 1, 0, item, C)
        rp.write_formula(r - 1, 1, f"=COUNTIF(Tickets!${column}$2:${column}$300,A{r})", C, len(mine))
        rp.write_formula(r - 1, 2, f"=B{r}-D{r}", C, len(mine) - closed)
        rp.write_formula(r - 1, 3,
                         f'=COUNTIFS(Tickets!${column}$2:${column}$300,A{r},Tickets!$L$2:$L$300,"Closed")', C, closed)
    end = top + len(items) + 2
    total = len(tickets)
    closed = sum(t["status"] == "Closed" for t in tickets)
    rp.write(end - 1, 0, "Total", BOLD)
    for col, letter, value in ((1, "B", total), (2, "C", total - closed), (3, "D", closed)):
        rp.write_formula(end - 1, col, f"=SUM({letter}{top + 2}:{letter}{end - 1})", BOLD, value)
    return end


end = block(2, "By type", TYPES, "F", "type")
block(end + 1, "By source", SOURCES, "E", "source")

# ---------------------------------------------------------------- Role details
rd = sheet("Role details", ["contact_id", "name", "role", "city", "budget", "product", "society", "flats", "team"],
           [11, 24, 16, 12, 14, 24, 18, 8, 18])
row = 1
for role, keys in (("Franchise lead", ["city", "budget"]), ("Vendor", ["product"]),
                   ("RWA contact", ["society", "flats"]), ("Employee", ["job"])):
    for c in D["contacts"]:
        if role in c["roles"]:
            x = c["extra"]
            rd.write_row(row, 0, [c["id"], c["name"], role] + [
                x.get(k, "") if k in keys else "" for k in ("city", "budget", "product", "society", "flats", "job")], C)
            row += 1
rd.autofilter(0, 0, row - 1, 8)

# ---------------------------------------------------------------- Stores and areas
sa = sheet("Stores and areas", ["area", "latitude", "longitude"] + stores + ["nearest_store"],
           [16, 10, 10, 11, 11, 11, 11, 12, 18])
for i, a in enumerate(areas):
    r = i + 2
    lat, lon = D["areas"][a]
    sa.write_row(i + 1, 0, [a, lat, lon], C)
    dists = []
    for j, s in enumerate(stores):
        slat, slon = D["stores"][s]
        col = "DEFGH"[j]
        dists.append(km((lat, lon), (slat, slon)))
        # Store coordinates are the same as the store's own area row.
        sref = areas.index(s) + 2
        sa.write_formula(i + 1, 3 + j, f"=SQRT((($B{r}-$B${sref})*111)^2+(($C{r}-$C${sref})*97.6)^2)", N, dists[-1])
    near = stores[dists.index(min(dists))] if min(dists) <= 10 else "Area not served"
    sa.write_formula(i + 1, 8, (
        f'=IF(MIN(D{r}:H{r})>10,"Area not served",INDEX($D$1:$H$1,MATCH(MIN(D{r}:H{r}),D{r}:H{r},0)))'), C, near)
sa.write(len(areas) + 2, 0, "Locations are approximate and made up. Distance is a straight line in km.", NOTE)

# ---------------------------------------------------------------- Access
ac = sheet("Access", ["Role", "Can see", "Can edit", "Export"], [32, 46, 30, 12])
for i, row_ in enumerate([
    ["Founder / admin", "Everything", "Everything", "Yes"],
    ["Central support", "Customers and all tickets", "Tickets", "No"],
    ["Team lead (franchise, HR, procurement, partnerships)", "Own category only", "Own category", "Ask admin"],
    ["Store owner, staff and riders", "Only the tasks sent to them on WhatsApp", 'Reply "Done"', "No"],
    ["Later: area manager", "Their own stores", "Their own stores' tickets", "No"],
    ["Later: store login (own system)", "Own store's tickets, phone numbers masked", "Own ticket status", "No"],
]):
    ac.write_row(i + 1, 0, row_, W)
ac.write("A9", "Export control", BOLD)
for i, line in enumerate([
    "Only the admin can export. Others ask and give a reason.",
    "The admin keeps a log: who, what, when and why.",
    "When someone leaves, access ends the same day and open tickets are reassigned.",
    "Staff use company numbers and the company WhatsApp account.",
]):
    ac.write(9 + i, 0, f"{i + 1}. {line}")

wb.close()
print(f"{OUT.name}: {len(D['entries'])} entries, {len(D['contacts'])} contacts, {len(tickets)} tickets, "
      f"{len(matches)} washermen for {S_STORE}")
