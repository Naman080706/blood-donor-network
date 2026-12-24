"""Build the conceptual (Chen) ERD: .drawio, .svg, .png.  Run:  python3 build_chen.py"""
import os, subprocess, sys
from erd_scene import Scene

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)                       # docs/exp3-erd
STAMP = "Naman Jain · 24BKT0140  ·  Blood Donor Network - Conceptual ERD (Chen)"
S = Scene(2600, 1560, "Experiment 3 - Blood Donor Network: conceptual ERD (Chen notation)", STAMP)

def aw(t): return max(96, int(8.4 * max(len(x) for x in t.split("\n")) + 30))

def attr(ent, name, x, y, sub="plain"):
    sid = f"a_{ent}_{name}".replace(" ", "_").replace("\n", "")
    S.shape(sid, "attr", x, y, aw(name), 42, name, sub)
    return sid

def row(ent, y, cx, items, parent=None):
    """items: (name, sub) ; centred row of attributes joined to the entity (or to a composite parent)"""
    ws = [aw(n) for n, _ in items]; gap = 14
    total = sum(ws) + gap * (len(ws) - 1); x = cx - total / 2
    for (n, sub), w in zip(items, ws):
        sid = attr(ent, n, x + w / 2, y, sub); x += w + gap
        S.edge(parent or ent, sid)

# ---- entities ---------------------------------------------------------
S.shape("HOSPITAL", "entity", 580, 430, 170, 64, "HOSPITAL")
S.shape("BLOOD_BANK", "entity", 1400, 430, 190, 64, "BLOOD_BANK")
S.shape("BLOOD_STOCK", "weak", 2220, 430, 200, 70, "BLOOD_STOCK")
S.shape("BLOOD_REQUEST", "entity", 580, 900, 200, 64, "BLOOD_REQUEST")
S.shape("MATCH", "assoc", 990, 900, 210, 104, "MATCH")
S.shape("DONOR", "entity", 1400, 900, 170, 64, "DONOR")
S.shape("DONATION", "entity", 2220, 900, 170, 64, "DONATION")
S.shape("SMS_ALERT", "weak", 990, 1330, 190, 70, "SMS_ALERT")

# ---- relationships ----------------------------------------------------
def rel(sid, x, y, label, ident=False, w=150, h=80):
    S.shape(sid, "rel", x, y, w, h, label, "id" if ident else "plain")
rel("APPROVES", 990, 430, "APPROVES")
rel("VERIFIES", 1400, 665, "VERIFIES")
rel("RAISES", 580, 665, "RAISES")
rel("HOLDS", 1810, 430, "HOLDS", ident=True)
rel("RECORDS", 1810, 665, "RECORDS")
rel("MAKES", 1810, 900, "MAKES")
rel("SENT_FOR", 990, 1115, "SENT_FOR", ident=True, w=170)

# entity -- relationship lines: cardinality label sits next to the entity end.
S.edge("BLOOD_BANK", "APPROVES", label="1", lt=0.22);   S.edge("HOSPITAL", "APPROVES", label="N", lt=0.22)
S.edge("BLOOD_BANK", "VERIFIES", label="1", lt=0.25);   S.edge("DONOR", "VERIFIES", label="N", lt=0.25)
S.edge("HOSPITAL", "RAISES", label="1", lt=0.25);       S.edge("BLOOD_REQUEST", "RAISES", label="N", lt=0.25, double=True)
S.edge("BLOOD_BANK", "HOLDS", label="1", lt=0.22);      S.edge("BLOOD_STOCK", "HOLDS", label="N", lt=0.22, double=True)
S.edge("BLOOD_BANK", "RECORDS", label="1", lt=0.2);     S.edge("DONATION", "RECORDS", label="N", lt=0.2, double=True)
S.edge("DONOR", "MAKES", label="1", lt=0.22);           S.edge("DONATION", "MAKES", label="N", lt=0.22, double=True)
S.edge("MATCH", "SENT_FOR", label="1", lt=0.25);        S.edge("SMS_ALERT", "SENT_FOR", label="N", lt=0.25, double=True)
S.edge("BLOOD_REQUEST", "MATCH", label="M", lt=0.2);    S.edge("DONOR", "MATCH", label="N", lt=0.2)

# ---- attributes -------------------------------------------------------
K, P, M_, D_ = "key", "pkey", "multi", "derived"
row("HOSPITAL", 300, 580, [("hospital_id", K), ("name", "plain"), ("registration_no", "plain")])
row("HOSPITAL", 170, 580, [("approval_status", "plain"), ("approved_at", "plain"), ("location", "plain"), ("phone", "plain")])
addr = attr("HOSPITAL", "address", 330, 545); S.edge("HOSPITAL", addr)
row("HOSPITAL", 655, 250, [("street", "plain"), ("city", "plain"), ("pincode", "plain")], parent=addr)

row("BLOOD_BANK", 300, 1400, [("blood_bank_id", K), ("name", "plain"), ("license_no", "plain")])
row("BLOOD_BANK", 170, 1400, [("city", "plain"), ("phone", "plain"), ("email", "plain")])

row("BLOOD_STOCK", 300, 2220, [("blood_group", P), ("units_available", "plain"), ("last_updated", "plain")])

row("BLOOD_REQUEST", 1085, 480, [("request_id", K), ("blood_group", "plain"), ("units_needed", "plain"), ("urgency", "plain"), ("status", "plain"), ("created_at", "plain"), ("closed_at", "plain")])

row("MATCH", 745, 990, [("match_id", K), ("distance_km", "plain"), ("matched_at", "plain"), ("response", "plain"), ("responded_at", "plain")])

row("DONOR", 780, 1610, [("age", D_), ("gender", "plain"), ("email", "plain")])
row("DONOR", 1075, 1400, [("donor_id", K), ("full_name", "plain"), ("date_of_birth", "plain"), ("phone", M_), ("city", "plain")])
row("DONOR", 1215, 1610, [("blood_group", "plain"), ("location", "plain"), ("consent_given", "plain"), ("consent_at", "plain"), ("is_available", "plain"), ("verification_status", "plain"), ("verified_at", "plain")])

row("DONATION", 1060, 2220, [("donation_id", K), ("donated_on", "plain"), ("volume_ml", "plain")])

row("SMS_ALERT", 1460, 990, [("attempt_no", P), ("status", "plain"), ("sent_at", "plain"), ("delivered_at", "plain"), ("provider_ref", "plain")])

# legend (bottom right)
lx, ly = 2050, 1340
S.shape("lg_e", "entity", lx, ly, 120, 34, "ENTITY"); S.shape("lg_w", "weak", lx + 150, ly, 130, 40, "WEAK ENTITY")
S.shape("lg_a", "assoc", lx + 330, ly, 150, 56, "ASSOCIATIVE")
S.shape("lg_r", "rel", lx, ly + 80, 110, 56, "REL."); S.shape("lg_i", "rel", lx + 150, ly + 80, 110, 56, "IDENT.", "id")
S.shape("lg_k", "attr", lx, ly + 160, 120, 36, "key", "key"); S.shape("lg_p", "attr", lx + 140, ly + 160, 120, 36, "partial key", "pkey")
S.shape("lg_m", "attr", lx + 280, ly + 160, 130, 36, "multivalued", "multi"); S.shape("lg_d", "attr", lx + 430, ly + 160, 120, 36, "derived", "derived")
S.texts.append((lx - 60, ly - 50, "Legend  -  double line = total participation, single line = partial;  1 / N / M = cardinality", 14, "start", "#333", False))

if __name__ == "__main__":
    open(os.path.join(OUT, "conceptual-erd-chen.drawio"), "w").write(S.drawio())
    svg = os.path.join(OUT, "conceptual-erd-chen.svg"); open(svg, "w").write(S.svg())
    subprocess.run(["rsvg-convert", "-w", "3900", svg, "-o", os.path.join(OUT, "conceptual-erd-chen.png")], check=True)
    print("chen ok")
