# Used by .github/workflows/save-copy.yml: checks the sheet's answer and writes snap.json only if it is usable.
import json, sys, datetime
src, dst = sys.argv[1], sys.argv[2]
try:
    d = json.load(open(src))
except Exception as e:
    print("Not JSON:", e); sys.exit(1)
s = d.get("data") or {}
items = s.get("items") or []
if not d.get("ok") or not items:
    print("Unusable answer:", d.get("error", ""), "items", len(items)); sys.exit(1)
try:
    old = json.load(open(dst))
except Exception:
    old = {}
if old.get("at") == s.get("at") and old.get("items") == items and old.get("late") == s.get("late"):
    print("Same copy as before:", s.get("at"), "(time of check updated)")
out = {"at": s.get("at", ""), "saved": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ"), "items": items, "late": s.get("late")}
json.dump(out, open(dst, "w"), ensure_ascii=False, separators=(",", ":"))
print("Saved:", s.get("at"), "|", len(items), "machines |", sum(1 for k, v in items if v.get("det")), "with Data Base row")
