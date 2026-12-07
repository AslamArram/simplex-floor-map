# Used by .github/workflows/save-copy.yml (owner 7 Dec 2026): checks the sheet's map answer (?page=data) and writes
# feed.json (map positions + card data) only if it is usable and changed, so the page can show it at once.
import json, sys, datetime
src, dst = sys.argv[1], sys.argv[2]
try:
    d = json.load(open(src))
except Exception as e:
    print("Not JSON:", e); sys.exit(1)
data = d.get("data") or {}
if not d.get("ok") or not data.get("grid"):
    print("Unusable answer:", d.get("error", "")); sys.exit(1)
try:
    old = json.load(open(dst))
except Exception:
    old = {}
if old.get("data") == data:
    print("Same map as before"); sys.exit(0)
json.dump({"saved": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"), "data": data}, open(dst, "w"), ensure_ascii=False, separators=(",", ":"))
print("Saved map copy:", data["grid"][0][4] if data["grid"] and len(data["grid"][0]) > 4 else "")
