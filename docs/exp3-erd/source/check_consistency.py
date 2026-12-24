"""Cross-check: Chen ERD (conceptual) vs the MySQL schema (logical). Writes outputs/consistency-check.txt"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_chen as C
M = json.load(open(os.path.join(HERE, "model.json")))
ENT = {"BLOOD_BANK": "blood_bank", "HOSPITAL": "hospital", "DONOR": "donor", "BLOOD_REQUEST": "blood_request",
       "MATCH": "request_match", "SMS_ALERT": "sms_alert", "DONATION": "donation", "BLOOD_STOCK": "blood_stock"}
# conceptual attribute -> database column(s); everything else maps to the column of the same name
SPECIAL = {("HOSPITAL", "location"): ["latitude", "longitude"], ("DONOR", "location"): ["latitude", "longitude"],
           ("HOSPITAL", "address"): [], ("DONOR", "age"): [], ("DONOR", "phone"): []}
attrs = {}
for sid, s in C.S.shapes.items():
    if s["kind"] == "attr" and sid.startswith("a_") and not sid.startswith("a_lg"):
        ent = next(e for e in sorted(ENT, key=len, reverse=True) if sid.startswith("a_" + e + "_"))
        attrs.setdefault(ent, []).append(s["label"])
fkcols = {(f["table"], f["col"]) for f in M["fks"]}
lines, ok = [], True
for e, t in ENT.items():
    cols = {c["name"] for c in M["tables"][t]}
    covered = set()
    for a in attrs[e]:
        if (e, a) in SPECIAL: covered.update(SPECIAL[(e, a)])
        else:
            if a not in cols: lines.append(f"MISSING in DB : {e}.{a} has no column in {t}"); ok = False
            covered.add(a)
    fks = {c for c in cols if (t, c) in fkcols}
    left = cols - covered - fks
    lines.append(f"{e:14s} -> {t:14s} conceptual attrs {len(attrs[e]):2d} | columns {len(cols):2d} | FK columns {len(fks)} | columns with no conceptual attribute: {sorted(left) or 'none'}")
    if left: ok = False
lines.append("Derived/multivalued/composite handled by design: DONOR.age (derived, not stored), DONOR.phone (multivalued -> donor_phone),")
lines.append("  HOSPITAL.address (composite -> street, city, pincode), location (-> latitude, longitude).")
lines.append(f"Foreign keys in database: {len(M['fks'])} ; relationships in Chen ERD that need one: 9 (APPROVES, VERIFIES, RAISES, HOLDS, RECORDS, MAKES, SENT_FOR, MATCH x2) + donor_phone")
lines.append("Total participation (double line) <-> NOT NULL foreign key / identifying key:")
tot = {"RAISES": ("blood_request", "hospital_id"), "HOLDS": ("blood_stock", "blood_bank_id"), "RECORDS": ("donation", "blood_bank_id"),
       "MAKES": ("donation", "donor_id"), "SENT_FOR": ("sms_alert", "match_id")}
for r, (t, c) in tot.items():
    col = next(x for x in M["tables"][t] if x["name"] == c)
    good = not col["null"]; ok &= good
    lines.append(f"  {r:9s} {t}.{c:14s} NOT NULL = {good}")
lines.append("RESULT: " + ("CONSISTENT" if ok else "MISMATCH"))
open(os.path.join(OUT, "outputs", "consistency-check.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
