const TEAM = {
  "Pickup": {team: "Store", due: "15 min"}, "Complaint": {team: "Central support", due: "30 min"},
  "Franchise lead": {team: "Franchise sales", due: "1 hour"}, "Job applicant": {team: "HR", due: "24 hours"},
  "Vendor": {team: "Procurement", due: "48 hours"}, "RWA contact": {team: "Partnerships", due: "24 hours"}
};
const CATEGORY = {"Pickup": "Customer", "Complaint": "Customer"}; // other types are also the category name
// Order matters: a complaint always wins, and "franchise" wins over general words.
const KEYWORDS = [
  ["Complaint", /daag|stain|missing|refund|fade|\blate\b|damage|toot|bad service|complaint|kharab/i],
  ["Franchise lead", /franchise/i],
  ["RWA contact", /\brwa\b|society/i],
  ["Job applicant", /washerman|dhobi|naukri|\bjobs?\b|vacancy/i],
  ["Vendor", /supply|supplier|vendor|wholesale|we sell/i],
  ["Pickup", /pick ?up|collect/i]
];
const cleanPhone = raw => {
  const d = String(raw).replace(/\D/g, "").replace(/^(0|91)(?=\d{10}$)/, "");
  return /^[6-9]\d{9}$/.test(d) ? "+91" + d : null;
};
const km = (a, b) => Math.hypot((a[0] - b[0]) * 111, (a[1] - b[1]) * 97.6);
function nearestStore(area) {
  if (!AREAS[area]) return null;
  const [name, d] = Object.entries(STORES).map(([n, p]) => [n, km(AREAS[area], p)]).sort((x, y) => x[1] - y[1])[0];
  return d <= 10 ? name : null;
}
function classify(source, message) {
  if (source === "Franchise portal") return ["Franchise lead", "Source"];
  const hit = KEYWORDS.find(([, re]) => re.test(message));
  return hit ? [hit[0], "Keyword"] : [null, "Human"];
}
const db = {contacts: new Map(), tickets: []};
function receive([time, source, name, rawPhone, area, message, label, status, extra = {}]) {
  const phone = cleanPhone(rawPhone);
  if (!phone) return {error: "Enter a 10-digit mobile number that starts with 6, 7, 8 or 9."};
  let [type, by] = classify(source, message);
  if (!type && label) type = label; // a human chose this one
  const store = nearestStore(area);
  const known = db.contacts.has(phone);
  if (!known) db.contacts.set(phone, {id: "C" + String(db.contacts.size + 1).padStart(3, "0"), name, phone, area, store, source, category: null, roles: [], extra: {}});
  const c = db.contacts.get(phone);
  const role = type && (CATEGORY[type] || type);
  if (role) { if (!c.roles.includes(role)) c.roles.push(role); c.category ||= role; }
  Object.assign(c.extra, extra);
  c.last = time;
  const open = type && db.tickets.find(t => t.phone === phone && t.type === type && t.status === "Open");
  if (open) { open.messages.push(message); return {ticket: open, contact: c, known, joined: true, by}; }
  const rule = TEAM[type] || {team: "Human check", due: "15 min"};
  const owner = type === "Pickup" ? (store ? "Store: " + store : "Central support (area not served)") : rule.team;
  const ticket = {id: "T" + String(db.tickets.length + 1).padStart(3, "0"), time, source, name: c.name, phone, area, store,
    messages: [message], type: type || "Unclear", by, owner, due: rule.due, status: status || "Open"};
  db.tickets.push(ticket);
  return {ticket, contact: c, known, joined: false, by};
}
const daysAway = avail => Number(avail.replace(/\D/g, "")); // "Now" is 0, "In 7 days" is 7
function findWashermen(store, minExp, radius) {
  return [...db.contacts.values()].filter(c => c.extra.skill === "Washerman" && c.extra.exp >= minExp && AREAS[c.area])
    .map(c => ({...c, dist: km(AREAS[c.area], STORES[store])})).filter(c => c.dist <= radius)
    .sort((a, b) => daysAway(a.extra.avail) - daysAway(b.extra.avail) || a.dist - b.dist || b.extra.exp - a.extra.exp);
}
const ROLES = {
  "Founder / admin": {t: () => true, c: () => true, export: true},
  "Central support": {t: () => true, c: c => c.roles.includes("Customer")},
  "Franchise sales": {t: t => t.type === "Franchise lead", c: c => c.roles.includes("Franchise lead")},
  "HR": {t: t => t.type === "Job applicant", c: c => c.roles.some(r => r === "Job applicant" || r === "Employee")},
  "Procurement": {t: t => t.type === "Vendor", c: c => c.roles.includes("Vendor")},
  "Partnerships": {t: t => t.type === "RWA contact", c: c => c.roles.includes("RWA contact")},
  "Store owner, Sector 45 (later phase)": {t: t => t.store === "Sector 45" && ["Pickup", "Complaint"].includes(t.type), c: () => false, mask: true}
};
ENTRIES.forEach(receive);
EMPLOYEES.forEach(([name, p, job]) => db.contacts.set(cleanPhone(p), {id: "C" + String(db.contacts.size + 1).padStart(3, "0"),
  name, phone: cleanPhone(p), area: "", store: null, source: "Staff list", category: "Employee", roles: ["Employee"], extra: {job}, last: ""}));
