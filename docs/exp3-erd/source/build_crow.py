"""Logical ERD (crow's-foot) generated from source/model.json (introspected from MySQL).
Writes logical-erd-crowsfoot.{drawio,svg,png}.  Run:  python3 build_crow.py"""
import json, os, subprocess
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
M = json.load(open(os.path.join(HERE, "model.json")))
STAMP = "Naman Jain · 24BKT0140  ·  Blood Donor Network - Logical ERD (crow's-foot), from MySQL 8.0.46 schema"
NAVY = "#16365C"; FONT = "DejaVu Sans, Liberation Sans, Arial, sans-serif"
W, RH, HH = 270, 20, 28                          # table width, row height, header height
POS = {  # table -> (x, y)
 "hospital": (30, 60), "blood_request": (30, 390), "request_match": (30, 650), "sms_alert": (30, 880),
 "blood_bank": (410, 60), "donation": (410, 330),
 "blood_stock": (790, 60), "donor": (790, 230), "donor_phone": (790, 620)}
def tinfo(t):
    x, y = POS[t]; return dict(x=x, y=y, h=HH + RH * len(M["tables"][t]), cols=M["tables"][t])
T = {t: tinfo(t) for t in M["tables"]}
def ctype(c):
    t = c["type"].upper()
    if t.startswith("ENUM"): return "ENUM"
    return t.replace(" UNSIGNED", " UNS")
def rowy(t, col, jit=0):
    i = [c["name"] for c in T[t]["cols"]].index(col)
    return T[t]["y"] + HH + RH * i + RH / 2 + jit
def tag(c):
    return ("PK" if c["key"] == "PRI" else "") + ("," if c["key"] == "PRI" and c["fk"] else "") + ("FK" if c["fk"] else "")

# (parent, pcol, child, ccol, parent_end, child_end, off (channel offset next to the child), pjit)
EDGES = [
 ("blood_bank", "blood_bank_id", "hospital", "approved_by", "zero_one", "zero_many", 38, 0),
 ("blood_bank", "blood_bank_id", "donor", "verified_by", "zero_one", "zero_many", 34, 9),
 ("blood_bank", "blood_bank_id", "blood_stock", "blood_bank_id", "one", "zero_many", 52, -3),
 ("blood_bank", "blood_bank_id", "donation", "blood_bank_id", "one", "zero_many", 0, 0),
 ("donor", "donor_id", "donation", "donor_id", "one", "zero_many", 36, 6),
 ("donor", "donor_id", "donor_phone", "donor_id", "one", "zero_many", 0, 0),
 ("donor", "donor_id", "request_match", "donor_id", "one", "zero_many", 62, -6),
 ("hospital", "hospital_id", "blood_request", "hospital_id", "one", "zero_many", 0, 0),
 ("blood_request", "request_id", "request_match", "request_id", "one", "zero_many", 0, 0),
 ("request_match", "match_id", "sms_alert", "match_id", "one", "zero_many", 0, 0),
]
def identifying(e):  # FK column is part of the child's primary key
    c = [c for c in T[e[2]]["cols"] if c["name"] == e[3]][0]; return c["key"] == "PRI"

def route(e):
    p, pc, c, cc, pe, ce, off, pj = e
    P, C = T[p], T[c]
    if P["x"] + W + 20 <= C["x"]:      ps, cs = "R", "L"
    elif C["x"] + W + 20 <= P["x"]:    ps, cs = "L", "R"
    else:                              ps, cs = ("B", "T") if P["y"] < C["y"] else ("T", "B")
    if ps in "LR":
        x0 = P["x"] + (W if ps == "R" else 0); y0 = rowy(p, pc, pj)
        x1 = C["x"] + (W if cs == "R" else 0); y1 = rowy(c, cc)
        n1 = 1 if cs == "R" else -1; xm = x1 + n1 * off
        pts = [(x0, y0), (xm, y0), (xm, y1), (x1, y1)]
        u0 = (1 if ps == "R" else -1, 0); u1 = (n1, 0)
    else:
        x = P["x"] + 40
        y0 = P["y"] + P["h"] if ps == "B" else P["y"]; y1 = C["y"] if cs == "T" else C["y"] + C["h"]
        pts = [(x, y0), (x, y1)]
        u0 = (0, 1 if ps == "B" else -1); u1 = (0, -1 if cs == "T" else 1)
    return pts, u0, u1

def symbol(x, y, u, kind):
    ux, uy = u; px, py = -uy, ux
    P = lambda d, s=0: (x + ux * d + px * s, y + uy * d + py * s)
    o = []
    def ln(a, b): o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#222" stroke-width="1.6"/>')
    def bar(d): ln(P(d, -7), P(d, 7))
    def circ(d): c = P(d); o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="5" fill="white" stroke="#222" stroke-width="1.6"/>')
    if kind == "one": bar(10); bar(16)
    elif kind == "zero_one": bar(10); circ(22)
    elif kind == "zero_many":
        tip = P(18)
        for s in (-8, 0, 8): ln(tip, P(0, s))
        circ(26)
    return "".join(o)

def svg():
    maxy = max(t["y"] + t["h"] for t in T.values()); w = 790 + W + 60; h = maxy + 90
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">',
         f'<rect width="{w}" height="{h}" fill="white"/>',
         f'<text x="30" y="34" font-size="20" font-weight="bold" fill="{NAVY}">Blood Donor Network - logical ERD (crow\'s-foot notation)</text>']
    sym = []
    for e in EDGES:
        pts, u0, u1 = route(e)
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        dash = "" if identifying(e) else ' stroke-dasharray="7 4"'
        o.append(f'<path d="{d}" fill="none" stroke="#333" stroke-width="1.5"{dash}/>')
        sym.append(symbol(*pts[0], u0, e[4])); sym.append(symbol(*pts[-1], u1, e[5]))
    for t, v in T.items():
        x, y, h_ = v["x"], v["y"], v["h"]
        o.append(f'<rect x="{x}" y="{y}" width="{W}" height="{h_}" fill="white" stroke="{NAVY}" stroke-width="2"/>')
        o.append(f'<rect x="{x}" y="{y}" width="{W}" height="{HH}" fill="#DCE6F2" stroke="{NAVY}" stroke-width="2"/>')
        o.append(f'<text x="{x+W/2}" y="{y+19}" font-size="15" font-weight="bold" text-anchor="middle" fill="{NAVY}">{t}</text>')
        for i, c in enumerate(v["cols"]):
            ry = y + HH + RH * i
            if c["key"] == "PRI": o.append(f'<rect x="{x+1}" y="{ry}" width="{W-2}" height="{RH}" fill="#F4F7FB"/>')
            o.append(f'<text x="{x+6}" y="{ry+14}" font-size="10.5" font-weight="bold" fill="#8A4B00">{tag(c)}</text>')
            nm = c["name"] + ("?" if c["null"] else "")
            st = ' font-weight="bold"' if c["key"] == "PRI" else (' font-style="italic"' if c["fk"] else "")
            o.append(f'<text x="{x+52}" y="{ry+14}" font-size="12.5"{st} fill="#111">{escape(nm)}</text>')
            o.append(f'<text x="{x+W-6}" y="{ry+14}" font-size="11" text-anchor="end" fill="#666">{escape(ctype(c))}</text>')
        o.append(f'<line x1="{x}" y1="{y+HH}" x2="{x+W}" y2="{y+HH}" stroke="{NAVY}" stroke-width="1.2"/>')
    o += sym
    ly = h - 62
    o.append(f'<text x="30" y="{ly}" font-size="12.5" fill="#333">PK = primary key · FK = foreign key (italic) · name? = NULL allowed · solid line = identifying (FK inside the child\'s PK) · dashed = non-identifying</text>')
    o.append(f'<text x="30" y="{ly+18}" font-size="12.5" fill="#333">Line ends: || exactly one · o| zero or one · o&lt; zero or many</text>')
    o.append(f'<text x="{w-20}" y="{h-14}" font-size="14" text-anchor="end" font-weight="bold" fill="{NAVY}">{escape(STAMP)}</text>')
    o.append("</svg>"); return "\n".join(o), w, h

def drawio(w, h):
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    rid = {}
    for t, v in T.items():
        cells.append(f'<mxCell id="t_{t}" value="{t}" style="swimlane;fontStyle=1;childLayout=stackLayout;horizontal=1;startSize={HH};horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=0;marginBottom=0;fillColor=#DCE6F2;strokeColor=#16365C;strokeWidth=2;fontSize=14;" vertex="1" parent="1"><mxGeometry x="{v["x"]}" y="{v["y"]}" width="{W}" height="{v["h"]}" as="geometry"/></mxCell>')
        for i, c in enumerate(v["cols"]):
            rid[(t, c["name"])] = f"r_{t}_{c['name']}"
            nm = c["name"] + ("?" if c["null"] else "")
            lab = f'<font color="#8A4B00"><b>{tag(c):<5}</b></font> {"<b>" if c["key"]=="PRI" else ""}{escape(nm)}{"</b>" if c["key"]=="PRI" else ""} <font color="#888888">: {escape(ctype(c))}</font>'
            cells.append(f'<mxCell id="r_{t}_{c["name"]}" value="{escape(lab, {chr(34): "&quot;"})}" style="text;html=1;strokeColor=none;fillColor={"#F4F7FB" if c["key"]=="PRI" else "none"};align=left;verticalAlign=middle;spacingLeft=6;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;" vertex="1" parent="t_{t}"><mxGeometry y="{HH+RH*i}" width="{W}" height="{RH}" as="geometry"/></mxCell>')
    arrow = {"one": "ERmandOne", "zero_one": "ERzeroToOne", "zero_many": "ERzeroToMany"}
    for i, e in enumerate(EDGES):
        st = f'edgeStyle=entityRelationEdgeStyle;fontSize=12;html=1;startArrow={arrow[e[4]]};endArrow={arrow[e[5]]};startFill=0;endFill=0;strokeWidth=1.5;' + ("" if identifying(e) else "dashed=1;")
        cells.append(f'<mxCell id="e{i}" style="{st}" edge="1" parent="1" source="{rid[(e[0], e[1])]}" target="{rid[(e[2], e[3])]}"><mxGeometry relative="1" as="geometry"/></mxCell>')
    cells.append(f'<mxCell id="title" value="Blood Donor Network - logical ERD (crow&apos;s-foot notation)" style="text;html=1;align=left;fontStyle=1;fontSize=18;fontColor=#16365C;" vertex="1" parent="1"><mxGeometry x="30" y="12" width="800" height="28" as="geometry"/></mxCell>')
    cells.append(f'<mxCell id="stamp" value="{escape(STAMP)}" style="text;html=1;align=right;fontStyle=1;fontSize=13;fontColor=#16365C;" vertex="1" parent="1"><mxGeometry x="{w-760}" y="{h-34}" width="740" height="22" as="geometry"/></mxCell>')
    return ('<mxfile host="app.diagrams.net"><diagram name="Logical ERD" id="crow"><mxGraphModel dx="1400" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" '
            f'pageWidth="{w}" pageHeight="{h}" math="0" shadow="0"><root>' + "".join(cells) + "</root></mxGraphModel></diagram></mxfile>")

if __name__ == "__main__":
    s, w, h = svg()
    p = os.path.join(OUT, "logical-erd-crowsfoot.svg"); open(p, "w").write(s)
    open(os.path.join(OUT, "logical-erd-crowsfoot.drawio"), "w").write(drawio(w, h))
    subprocess.run(["rsvg-convert", "-w", "2600", p, "-o", os.path.join(OUT, "logical-erd-crowsfoot.png")], check=True)
    print("crow ok", w, h)
