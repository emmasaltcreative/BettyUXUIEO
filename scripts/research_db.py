#!/usr/bin/env python3
"""Research DB helper.
  check <url>...   exit 1 if any URL is already in the DB *or* was previously pruned
                   (a deleted source must not come back as a "new" find next week)
  add              add a source from args: id url title publisher category reliability takeaway
  prune-due        print whether the 2-month prune audit is due
  prune            mark stale candidates (last_confirmed > 55d) as 'review'; human/agent then sets 'removed'
                   55d < the 61d cycle, so an on-time run always surfaces the previous cycle's sources
  purge            delete sources with status 'removed' (moves them to research/pruned-log.json with reason)
  reconfirm <id>.. mark sources active and re-stamp last_confirmed to today
  drop <id> <why>  mark one source 'removed' with a reason, ready for purge
"""
import json, sys, datetime as dt, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "research"
DB = P / "research-db.json"
load = lambda: json.loads(DB.read_text())
save = lambda d: DB.write_text(json.dumps(d, indent=2) + "\n")
norm = lambda u: u.split("#")[0].rstrip("/").lower()
today = dt.date.today()
STALE_DAYS = 55   # must be < the 61-day prune cycle, or an on-time run can never flag anything

def main(a):
    d = load(); cmd = a[0] if a else ""
    if cmd == "check":
        seen = {norm(s["url"]) for s in d["sources"]}
        lp = P / "pruned-log.json"
        pruned = {}
        if lp.exists():
            for e in json.loads(lp.read_text()): pruned[norm(e["url"])] = e
        dup = [u for u in a[1:] if norm(u) in seen]
        gone = [u for u in a[1:] if norm(u) in pruned and norm(u) not in seen]
        for u in dup: print("DUPLICATE:", u)
        for u in gone:
            e = pruned[norm(u)]
            print(f"PREVIOUSLY REMOVED ({e.get('removed')}): {u}\n  reason: {e.get('reason')}")
        sys.exit(1 if dup or gone else 0)
    if cmd == "add":
        id_, url, title, pub, cat, rel, take = a[1:8]
        if norm(url) in {norm(s["url"]) for s in d["sources"]}: sys.exit("already present")
        d["sources"].append(dict(id=id_, url=url, title=title, publisher=pub, category=cat, reliability=rel,
            first_used=today.isoformat(), last_confirmed=today.isoformat(), status="active", takeaway=take))
        save(d)
    elif cmd == "prune-due":
        due = dt.date.fromisoformat(d["next_prune_audit_due"])
        print("DUE" if today >= due else f"not due until {due}")
    elif cmd == "prune":
        n = 0
        for s in d["sources"]:
            if s["status"] == "active" and (today - dt.date.fromisoformat(s["last_confirmed"])).days > STALE_DAYS:
                s["status"] = "review"; n += 1
        d["last_prune_audit"] = today.isoformat()
        d["next_prune_audit_due"] = (today + dt.timedelta(days=61)).isoformat()
        save(d); print(f"{n} flagged for review")
    elif cmd == "reconfirm":
        for s in d["sources"]:
            if s["id"] in a[1:]: s["status"] = "active"; s["last_confirmed"] = today.isoformat()
        save(d); print("reconfirmed", " ".join(a[1:]))
    elif cmd == "drop":
        for s in d["sources"]:
            if s["id"] == a[1]: s["status"] = "removed"; s["prune_reason"] = a[2]
        save(d); print("dropped", a[1])
    elif cmd == "purge":
        gone = [s for s in d["sources"] if s["status"] == "removed"]
        d["sources"] = [s for s in d["sources"] if s["status"] != "removed"]
        lp = P / "pruned-log.json"
        log = json.loads(lp.read_text()) if lp.exists() else []
        log += [{"url": s["url"], "title": s.get("title"), "publisher": s.get("publisher"),
                 "first_used": s.get("first_used"), "removed": today.isoformat(),
                 "reason": s.get("prune_reason", "no longer current or superseded")} for s in gone]
        lp.write_text(json.dumps(log, indent=2) + "\n"); save(d); print(f"purged {len(gone)}")
    else: print(__doc__)
main(sys.argv[1:])
