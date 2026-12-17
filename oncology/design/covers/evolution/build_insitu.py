"""AC-08. Generate one illustrative cribriform pattern from the AC-07 study."""
import argparse
from copy import deepcopy
from hashlib import sha256
from math import atan2, cos, degrees, dist, sin, tau
from random import Random
import xml.etree.ElementTree as ET

from build_duct import HERE, SVG, add, apical, layer, local, point, xy
from build_expansion import GAP, SITES, STUDY, proof

OUTPUT = HERE / "in-situ.svg"
PIN = "d8d8740770b700d08282df91ef48d7406bd9a98e935dd1b643575ed8289cd313"
# Retain the existing secondary opening and add round spaces at differing depths.
SPACES = [(289, 551, 9), (212, 559, 14), (391, 565, 17),
          (338, 606, 12), (264, 643, 20)]
PRIOR = [p for i, row in enumerate(SITES) for j, p in enumerate(row) if (i, j) != GAP]


def sites():
    boundary = [point(t, apical(t)) for t in (i*tau/360 for i in range(360))]
    rng = Random(808)
    points = PRIOR.copy()

    def place(p):
        x, y = p
        if any(dist(p, q) < 17.4 for q in points):
            return
        if any(dist(p, (u, v)) < r+9 for u, v, r in SPACES):
            return
        if min(dist(p, q) for q in boundary) < 10:
            return
        crosses = sum((a > y) != (b > y) and x < u+(v-u)*(y-a)/(b-a)
                      for (u, a), (v, b) in zip(boundary, boundary[1:]+boundary[:1]))
        if crosses % 2:
            points.append(p)

    for u, v, r in SPACES[1:]:
        count = round(tau*(r+10)/20)
        for i in range(count):
            t = (i+.22)*tau/count
            place((u+(r+10)*cos(t), v+(r+10)*sin(t)))
    for _ in range(9000):
        place((rng.uniform(163, 448), rng.uniform(487, 701)))
    return points


def region(center, points):
    """Nearest-site polygon. The exact lumen path clips the peripheral edges."""
    x, y = center
    vertices = [(x-36, y-36), (x+36, y-36), (x+36, y+36), (x-36, y+36)]
    for u, v in points:
        if (u, v) == center:
            continue
        def side(p):
            return (p[0]-(x+u)/2)*(u-x) + (p[1]-(y+v)/2)*(v-y)
        cut = []
        for a, b in zip(vertices, vertices[1:]+vertices[:1]):
            da, db = side(a), side(b)
            if da <= 0:
                cut.append(a)
            if (da <= 0) != (db <= 0):
                cut.append(tuple(m+(n-m)*da/(da-db) for m, n in zip(a, b)))
        vertices = cut

    def edge(a, b):
        return xy([.82*m+.18*n for m, n in zip(a, b)])

    path = ["M" + edge(vertices[0], vertices[-1])]
    for i, a in enumerate(vertices):
        b = vertices[(i+1) % len(vertices)]
        path.append(f"Q{xy(a)} {edge(a,b)} L{edge(b,a)}")
    return " ".join(path) + " Z"


def study():
    ET.register_namespace("", SVG)
    raw = STUDY.read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("Review the AC-07 geometry before extending the focus.")
    root = ET.fromstring(raw)
    root.find("{*}desc").text = (
        "Illustrative cribriform ductal carcinoma in situ. Gold epithelial cells surround "
        "round spaces inside a continuous basement membrane. One possible pattern. "
        "No diagnosis, measured scale or prediction of progression.")
    duct = root.find("./*[@id='normal-duct']")
    group = layer(duct, "in-situ", "10–13 s • Cribriform DCIS")
    # Keep the original focal cells on top, including their exact contours.
    duct.remove(group)
    duct.insert(list(duct).index(duct.find("./*[@id='atypia']")), group)
    lining = layer(group, "in-situ-lining", "Duct lining")
    for i in range(1, 33):
        if 23 <= i <= 26:
            continue
        cell = deepcopy(duct.find(f".//*[@id='luminal-{i:02}']"))
        cell.set("id", f"lining-{i:02}")
        cell[0].attrib.update(fill="url(#focus-0)", stroke="#754145")
        cell[1].set("stroke", "none")
        cell.find("{*}g")[0].set("stroke", "#aa6553")
        lining.append(cell)
    clip = add(root.find("{*}defs"), "clipPath", id="in-situ-limit")
    outline = duct.find("./*[@id='lumen']")[0].get("d")
    for x, y, r in SPACES:
        outline += f" M{x-r},{y} a{r},{r} 0 1 0 {2*r},0 a{r},{r} 0 1 0 {-2*r},0Z"
    add(clip, "path", d=outline, clip_rule="evenodd")
    field = layer(group, "cribriform", "Intraductal cells and secondary spaces")
    field.set("clip-path", "url(#in-situ-limit)")
    add(field, "rect", x=150, y=480, width=310, height=230, fill="#d18a50")
    points = sites()
    rng = Random(811)
    for i, center in enumerate(points[len(PRIOR):]):
        x, y = center
        cell = add(field, "g", id=f"dcis-{i:03}")
        tone = int(x > 310 + 12*sin(y/13))
        add(cell, "path", d=region(center, points), fill=f"url(#focus-{tone})",
            stroke="#854849", stroke_width="1.05")
        u, v, _ = min(SPACES, key=lambda s: dist(s[:2], center)-s[2])
        angle = degrees(atan2(y-v, x-u)) + rng.uniform(-10, 10)
        nucleus = local(cell, center, angle)
        add(nucleus, "ellipse", rx="7.5", ry=round(rng.uniform(5.9, 6.9), 2),
            fill="url(#nucleoplasm)", stroke="#ac6552", stroke_width=".7")
        add(nucleus, "circle", cx=rng.randint(-3, 3), cy="-1", r="1.6", fill="#678997")
        add(nucleus, "circle", cx="-3", cy="2", r=".8", fill="#496b8b")
    for x, y, r in SPACES:
        add(field, "circle", cx=x, cy=y, r=r+.8, fill="none", stroke="#ffe6ab", stroke_width="1.5")
    ET.indent(root)
    return root


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--proof", action="store_true")
    args = parser.parse_args()
    data = ET.tostring(study(), encoding="utf-8") + b"\n"
    if args.check:
        if OUTPUT.read_bytes() != data:
            raise SystemExit("AC-08 differs from generator")
    else:
        OUTPUT.write_bytes(data)
    if args.proof:
        proof(ET.fromstring(data))
    print(sha256(data).hexdigest())
