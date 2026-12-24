"""Tiny scene library: one scene description -> draw.io XML (.drawio) and SVG.
Used for the Chen ERD. Shapes: entity, weak, assoc, attr, rel.  Edges: line / double line."""
import math
from xml.sax.saxutils import escape

NAVY = "#16365C"
FONT = "DejaVu Sans, Liberation Sans, Arial, sans-serif"

class Scene:
    def __init__(self, w, h, title, stamp):
        self.w, self.h, self.title, self.stamp = w, h, title, stamp
        self.shapes, self.edges, self.texts = {}, [], []

    # kinds: entity weak assoc attr rel ; sub: key pkey multi derived plain, id=double for rel
    def shape(self, sid, kind, x, y, w, h, label, sub="plain"):
        self.shapes[sid] = dict(id=sid, kind=kind, x=x, y=y, w=w, h=h, label=label, sub=sub)

    def edge(self, a, b, double=False, label=None, lt=0.2, off=14, dashed=False):
        self.edges.append(dict(a=a, b=b, double=double, label=label, lt=lt, off=off, dashed=dashed))

    # --- geometry -----------------------------------------------------
    def _hit(self, s, tx, ty):
        """point where the ray from the centre of s towards (tx,ty) leaves s"""
        dx, dy = tx - s["x"], ty - s["y"]
        if dx == 0 and dy == 0: return s["x"], s["y"]
        hw, hh = s["w"] / 2, s["h"] / 2
        k = s["kind"]
        if k in ("entity", "weak", "assoc"):
            t = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
        elif k == "attr":
            t = 1 / math.sqrt((dx / hw) ** 2 + (dy / hh) ** 2)
        else:  # diamond
            t = 1 / (abs(dx) / hw + abs(dy) / hh)
        return s["x"] + dx * t, s["y"] + dy * t

    # --- SVG ----------------------------------------------------------
    def svg(self):
        o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" font-family="{FONT}">',
             f'<rect width="{self.w}" height="{self.h}" fill="white"/>']
        for e in self.edges:
            A, B = self.shapes[e["a"]], self.shapes[e["b"]]
            x1, y1 = self._hit(A, B["x"], B["y"]); x2, y2 = self._hit(B, A["x"], A["y"])
            dash = ' stroke-dasharray="6 4"' if e["dashed"] else ""
            if e["double"]:
                L = math.hypot(x2 - x1, y2 - y1) or 1
                nx, ny = -(y2 - y1) / L * 2.6, (x2 - x1) / L * 2.6
                for sgn in (1, -1):
                    o.append(f'<line x1="{x1+sgn*nx:.1f}" y1="{y1+sgn*ny:.1f}" x2="{x2+sgn*nx:.1f}" y2="{y2+sgn*ny:.1f}" stroke="#222" stroke-width="1.4"/>')
            else:
                o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#444" stroke-width="1.4"{dash}/>')
            if e["label"]:
                L = math.hypot(x2 - x1, y2 - y1) or 1
                px, py = x1 + (x2 - x1) * e["lt"], y1 + (y2 - y1) * e["lt"]
                nx, ny = -(y2 - y1) / L, (x2 - x1) / L
                if ny > 0: nx, ny = -nx, -ny           # push label to the upper side
                o.append(f'<text x="{px+nx*e["off"]:.1f}" y="{py+ny*e["off"]+5:.1f}" font-size="17" font-weight="bold" fill="#B00020" text-anchor="middle">{escape(e["label"])}</text>')
        for s in self.shapes.values():
            x, y, w, h, k, sub = s["x"], s["y"], s["w"], s["h"], s["kind"], s["sub"]
            fs = 15 if k == "attr" else 16
            ul = ""
            if k in ("entity", "weak", "assoc"):
                fill = "#E2F0D9" if k == "assoc" else "#DCE6F2"
                o.append(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" fill="{fill}" stroke="{NAVY}" stroke-width="2"/>')
                if k == "weak":
                    o.append(f'<rect x="{x-w/2+5}" y="{y-h/2+5}" width="{w-10}" height="{h-10}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>')
                if k == "assoc":
                    dw, dh = w - 28, h - 12
                    o.append(f'<polygon points="{x},{y-dh/2} {x+dw/2},{y} {x},{y+dh/2} {x-dw/2},{y}" fill="#FFF2CC" stroke="{NAVY}" stroke-width="1.6"/>')
                    fs = 13
            elif k == "rel":
                pts = f"{x},{y-h/2} {x+w/2},{y} {x},{y+h/2} {x-w/2},{y}"
                o.append(f'<polygon points="{pts}" fill="#FFF2CC" stroke="{NAVY}" stroke-width="2"/>')
                if sub == "id":
                    q = 7; w2, h2 = w - 2 * q * (w / h) / 1.0, h - 2 * q
                    pts2 = f"{x},{y-h/2+q} {x+w/2-q*w/h:.1f},{y} {x},{y+h/2-q} {x-w/2+q*w/h:.1f},{y}"
                    o.append(f'<polygon points="{pts2}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>')
                fs = 14
            else:  # attribute ellipse
                dash = ' stroke-dasharray="5 3"' if sub in ("derived", "pkey") else ""
                o.append(f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="{h/2}" fill="white" stroke="#333" stroke-width="1.5"{dash}/>')
                if sub == "multi":
                    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{w/2-5}" ry="{h/2-5}" fill="none" stroke="#333" stroke-width="1.3"/>')
                if sub in ("key", "pkey"): ul = ' text-decoration="underline"'
            lines = s["label"].split("\n")
            for i, t in enumerate(lines):
                ty = y + 5 + (i - (len(lines) - 1) / 2) * (fs + 1)
                o.append(f'<text x="{x}" y="{ty:.1f}" font-size="{fs}" text-anchor="middle" fill="#111"{ul}>{escape(t)}</text>')
        for (x, y, t, sz, anc, col, bold) in self.texts:
            o.append(f'<text x="{x}" y="{y}" font-size="{sz}" text-anchor="{anc}" fill="{col}"{" font-weight=\"bold\"" if bold else ""}>{escape(t)}</text>')
        o.append(f'<text x="{self.w-20}" y="{self.h-18}" font-size="17" text-anchor="end" fill="{NAVY}" font-weight="bold">{escape(self.stamp)}</text>')
        o.append("</svg>")
        return "\n".join(o)

    # --- draw.io ------------------------------------------------------
    def drawio(self):
        cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
        base = "whiteSpace=wrap;html=1;fontSize=13;"
        for s in self.shapes.values():
            k, sub = s["kind"], s["sub"]
            if k == "entity": st = base + "fillColor=#DCE6F2;strokeColor=#16365C;strokeWidth=2;fontStyle=1;"
            elif k == "weak": st = base + "shape=ext;double=1;fillColor=#DCE6F2;strokeColor=#16365C;strokeWidth=2;fontStyle=1;"
            elif k == "assoc": st = base + "fillColor=#E2F0D9;strokeColor=#16365C;strokeWidth=2;fontStyle=1;verticalAlign=top;"
            elif k == "rel": st = base + "shape=rhombus;fillColor=#FFF2CC;strokeColor=#16365C;strokeWidth=2;" + ("double=1;" if sub == "id" else "")
            else:
                st = base + "ellipse;fillColor=#FFFFFF;strokeColor=#333333;"
                if sub == "multi": st = base + "shape=doubleEllipse;fillColor=#FFFFFF;strokeColor=#333333;"
                if sub in ("derived", "pkey"): st += "dashed=1;"
                if sub in ("key", "pkey"): st += "fontStyle=4;"
            lab = escape(s["label"]).replace("\n", "&lt;br&gt;") if False else escape(s["label"]).replace("\n", "&#xa;")
            cells.append(f'<mxCell id="{s["id"]}" value="{lab}" style="{st}" vertex="1" parent="1"><mxGeometry x="{s["x"]-s["w"]/2}" y="{s["y"]-s["h"]/2}" width="{s["w"]}" height="{s["h"]}" as="geometry"/></mxCell>')
            if k == "assoc":
                dw, dh = s["w"] - 28, s["h"] - 24
                cells.append(f'<mxCell id="{s["id"]}_d" value="" style="shape=rhombus;fillColor=#FFF2CC;strokeColor=#16365C;html=1;" vertex="1" parent="1"><mxGeometry x="{s["x"]-dw/2}" y="{s["y"]-dh/2+8}" width="{dw}" height="{dh}" as="geometry"/></mxCell>')
        for i, e in enumerate(self.edges):
            st = "endArrow=none;html=1;strokeColor=#444444;strokeWidth=1.4;"
            if e["double"]: st = "shape=link;html=1;strokeColor=#222222;width=5;"
            if e["dashed"]: st += "dashed=1;"
            cells.append(f'<mxCell id="e{i}" style="{st}" edge="1" parent="1" source="{e["a"]}" target="{e["b"]}"><mxGeometry relative="1" as="geometry"/></mxCell>')
            if e["label"]:
                A, B = self.shapes[e["a"]], self.shapes[e["b"]]
                x1, y1 = self._hit(A, B["x"], B["y"]); x2, y2 = self._hit(B, A["x"], A["y"])
                L = math.hypot(x2 - x1, y2 - y1) or 1
                px, py = x1 + (x2 - x1) * e["lt"], y1 + (y2 - y1) * e["lt"]
                nx, ny = -(y2 - y1) / L, (x2 - x1) / L
                if ny > 0: nx, ny = -nx, -ny
                lx, ly = px + nx * e["off"], py + ny * e["off"]
                cells.append(f'<mxCell id="l{i}" value="{escape(e["label"])}" style="text;html=1;align=center;verticalAlign=middle;fontStyle=1;fontSize=14;fontColor=#B00020;" vertex="1" parent="1"><mxGeometry x="{lx-14:.1f}" y="{ly-10:.1f}" width="28" height="20" as="geometry"/></mxCell>')
        cells.append(f'<mxCell id="stamp" value="{escape(self.stamp)}" style="text;html=1;align=right;fontStyle=1;fontSize=14;fontColor=#16365C;" vertex="1" parent="1"><mxGeometry x="{self.w-420}" y="{self.h-40}" width="400" height="24" as="geometry"/></mxCell>')
        cells.append(f'<mxCell id="title" value="{escape(self.title)}" style="text;html=1;align=left;fontStyle=1;fontSize=18;fontColor=#16365C;" vertex="1" parent="1"><mxGeometry x="20" y="14" width="1200" height="28" as="geometry"/></mxCell>')
        return ('<mxfile host="app.diagrams.net"><diagram name="Chen ERD" id="chen"><mxGraphModel dx="1400" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" '
                f'pageWidth="{self.w}" pageHeight="{self.h}" math="0" shadow="0"><root>' + "".join(cells) + "</root></mxGraphModel></diagram></mxfile>")
