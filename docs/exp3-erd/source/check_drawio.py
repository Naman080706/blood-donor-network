"""Structural check of .drawio files: unique ids, parents exist, vertices have geometry, edge ends exist."""
import sys, os, xml.etree.ElementTree as ET
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = []
for f in ("conceptual-erd-chen.drawio", "logical-erd-crowsfoot.drawio"):
    root = ET.parse(os.path.join(OUT, f)).getroot()
    cells = root.findall(".//mxCell"); ids = [c.get("id") for c in cells]; S = set(ids)
    errs = []
    if len(S) != len(ids): errs.append("duplicate ids")
    v = e = 0
    for c in cells:
        if c.get("parent") and c.get("parent") not in S: errs.append("missing parent " + c.get("id"))
        if c.get("vertex") == "1":
            v += 1
            g = c.find("mxGeometry")
            if g is None or not g.get("width") or not g.get("height"): errs.append("no geometry " + c.get("id"))
        if c.get("edge") == "1":
            e += 1
            for k in ("source", "target"):
                if c.get(k) not in S: errs.append("edge %s %s missing" % (c.get("id"), k))
    res.append("%s: %d vertices, %d edges, %s" % (f, v, e, "OK" if not errs else errs))
open(os.path.join(OUT, "outputs", "drawio-structure-check.txt"), "w").write("\n".join(res) + "\n"); print("\n".join(res))
