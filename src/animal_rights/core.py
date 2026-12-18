"""Core of ARA 1570 Animal Rights Notebook: records, readiness, urgency, next steps."""
from collections import Counter

KINDS = {"neglect", "abandonment", "cruelty", "wildlife", "domestic"}
BUCKETS = {"resolved": "done", "reported": "progress", "to_report": "open"}

def validate(items):
    if not items:
        raise ValueError("no items")
    for it in items:
        if not it.get("name"):
            raise ValueError("item without name")
        if it.get("kind") not in KINDS:
            raise ValueError(f"unknown kind: {it.get('kind')}")
        if it.get("status") not in BUCKETS:
            raise ValueError(f"unknown status: {it.get('status')}")
        if not (1 <= int(it["level"]) <= 5):
            raise ValueError("level must be 1-5")
        if int(it.get("evidence", 0)) < 0:
            raise ValueError("negative evidence")

def _action(it):
    bucket = BUCKETS[it["status"]]
    if bucket == "done":
        return "keep_record"
    if int(it["level"]) >= 4 and int(it.get("evidence", 0)) == 0:
        return "collect_evidence"
    if int(it["level"]) >= 4:
        return "escalate"
    if int(it.get("evidence", 0)) == 0:
        return "collect_evidence"
    return "follow_up" if bucket == "progress" else "start"

def analyze(items):
    validate(items)
    ordered = sorted(items, key=lambda x: (-int(x["level"]), x["name"]))
    done = sum(1 for i in items if BUCKETS[i["status"]] == "done")
    prog = sum(1 for i in items if BUCKETS[i["status"]] == "progress")
    readiness = round((done + 0.5 * prog) / len(items) * 100)
    urgent = [i["name"] for i in ordered if int(i["level"]) >= 4 and BUCKETS[i["status"]] != "done"]
    gaps = [i["name"] for i in ordered if int(i.get("evidence", 0)) == 0 and BUCKETS[i["status"]] != "done"]
    return {
        "agent": "ara1570", "date": "2026-12-18", "count": len(items),
        "readiness_pct": readiness, "urgent_count": len(urgent), "urgent": urgent,
        "evidence_gaps": gaps,
        "avg_level": round(sum(int(i["level"]) for i in items) / len(items), 2),
        "by_kind": dict(sorted(Counter(i["kind"] for i in items).items())),
        "by_status": dict(sorted(Counter(i["status"] for i in items).items())),
        "items": ordered,
        "next_steps": [{"name": i["name"], "action": _action(i)} for i in ordered if BUCKETS[i["status"]] != "done"],
    }

def demo_items():
    return [
        {"name": 'Dog without water, Rua das Flores', "kind": "neglect", "level": 5, "status": "to_report", "evidence": 3},
        {"name": 'Abandoned cat colony, market', "kind": "abandonment", "level": 4, "status": "reported", "evidence": 5},
        {"name": 'Caged wild bird for sale', "kind": "wildlife", "level": 4, "status": "to_report", "evidence": 2},
        {"name": 'Horse cart overload', "kind": "cruelty", "level": 3, "status": "reported", "evidence": 1},
        {"name": 'Stray dog sterilization drive', "kind": "domestic", "level": 2, "status": "resolved", "evidence": 4},
        {"name": 'Kennel hygiene complaint', "kind": "neglect", "level": 3, "status": "reported", "evidence": 0},
    ]

def chart_svg(items):
    s = analyze(items)
    ordered = s["items"]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="ARA 1570 level by record">',
           '<rect width="880" height="460" fill="#0a0f16"/>',
           '<text x="40" y="46" font-family="monospace" font-size="23" font-weight="700" fill="#f4f7fb">ARA 1570 — Animal Rights Notebook (level 1-5)</text>']
    for i, it in enumerate(ordered):
        y = 80 + i * 56
        wdt = int(it["level"]) / 5 * 430
        name = it["name"][:34]
        out.append(f'<text x="40" y="{y+22}" font-family="monospace" font-size="14" fill="#c9d6e8">{name}</text>')
        out.append(f'<rect x="360" y="{y}" width="{wdt:.1f}" height="32" rx="9" fill="#fb923c"/>')
        out.append(f'<text x="{372+wdt:.1f}" y="{y+22}" font-family="monospace" font-size="15" font-weight="700" fill="#ffffff">{it["level"]}/5</text>')
    out.append(f'<text x="40" y="440" font-family="monospace" font-size="14" fill="#facc15">readiness {s["readiness_pct"]}% · urgent open {s["urgent_count"]} · fictional demo 2026-12-18</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
