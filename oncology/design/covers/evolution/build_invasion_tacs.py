"""AC-12C. Render an isolated TACS-inspired invasion candidate."""
import argparse
from hashlib import sha256
from math import cos, sin, tau
from random import Random
import xml.etree.ElementTree as ET

from build_duct import HERE, SVG, add, layer, local, xy
from build_insitu import OUTPUT as SOURCE

OUTPUT = HERE / "invasion-tacs.svg"
PIN = "144b549710e7b112a4023849382593f67dd8367b116746de887fadc788e67c3b"
OPENING = "M450,609 L488,629 465,671 428,650 Z"
SITES = [(463, 631), (455, 648), (481, 637), (472, 657), (491, 655),
         (479, 673), (497, 677), (514, 667), (510, 693), (531, 680),
         (526, 704), (545, 693)]


def outline(center, rng):
    """Round an irregular perimeter constrained by neighboring cell centers."""
    x, y = center
    points = []
    for i in range(12):
        angle = tau*i/12
        a, b = cos(angle), sin(angle)
        radius = rng.uniform(10.5, 13.4)
        for u, v in SITES:
            dx, dy = u-x, v-y
            dot = a*dx+b*dy
            if dot > 0:
                radius = min(radius, (dx*dx+dy*dy)/(2*dot)-.25)
        points.append((x+a*radius, y+b*radius))

    def midpoint(p, q):
        return xy([(m+n)/2 for m, n in zip(p, q)])

    path = "M" + midpoint(points[-1], points[0])
    for p, q in zip(points, points[1:]+points[:1]):
        path += f" Q{xy(p)} {midpoint(p, q)}"
    return path + " Z"


def stromal_changes(duct):
    stroma = duct.find("./*[@id='stroma']")
    # Reposition the two nearest resident cells so the new nest remains visible.
    stroma.find("./*[@id='fibroblasts']")[1].set("transform", "translate(480,710) rotate(37)")
    stroma.find("./*[@id='resident-immune']")[0].set("transform", "translate(515,632) rotate(30)")
    detail = layer(stroma, "periductal-response", "Local stromal changes")
    rng = Random(901)
    # Synthetic orientation sectors; not measured collagen or a causal model.
    dense = layer(detail, "tacs-1", "TACS-1 inspired collagen accumulation")
    tangent = layer(detail, "tacs-2", "TACS-2 inspired tangential fibers")
    radial = layer(detail, "tacs-3", "TACS-3 inspired radial fibers")
    for i in range(14):
        x, y = 420+rng.uniform(-12, 12), 720+i*2.4
        add(dense, "path", d=f"M{x:.2f},{y:.2f} q18,-9 34,4 t24,8",
            fill="none", stroke="#7dc6bc", stroke_width=".85", opacity=".30")
    for i in range(8):
        x, y = 493+i*3.1, 612-i*2.0
        # Tangential fibers follow the oblique duct interface near this sector.
        add(tangent, "path", d=f"M{x:.2f},{y:.2f} q20,15 31,40",
            fill="none", stroke="#7dc6bc", stroke_width="1.05", opacity=".38")
    for i in range(10):
        x, y = 546+i*2.1, 708-i*3.2
        # Outward fibers are oriented away from the tumor-stroma boundary.
        dx, dy = rng.uniform(24, 39), rng.uniform(16, 30)
        add(radial, "path", d=f"M{x:.2f},{y:.2f} q{dx*.45:.2f},{dy*.6:.2f} {dx:.2f},{dy:.2f}",
            fill="none", stroke="#7dc6bc", stroke_width="1.15", opacity=".45")
    for x, y, angle in [(543, 648, 32), (455, 689, -46), (552, 724, -14)]:
        cell = local(detail, (x, y), angle)
        add(cell, "path", d="M-26,3 Q-14,1 -6,-4 C2,-9 12,1 26,-4 Q14,0 6,4 C-3,9 -10,0 -26,3Z",
            fill="#579da6")
        add(cell, "ellipse", rx="7", ry="3", fill="#163449")
    for x, y in [(509, 644), (523, 619), (493, 705), (563, 677), (439, 677)]:
        cell = local(detail, (x, y), 0)
        add(cell, "circle", r="6.2", fill="#96add5")
        add(cell, "circle", cx="-.6", cy=".3", r="4.6", fill="#324466")


def study():
    ET.register_namespace("", SVG)
    raw = SOURCE.read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("Recheck the boundary and stromal coordinates against AC-08.")
    root = ET.fromstring(raw)
    root.find("{*}desc").text = (
        "One possible focus of invasive breast carcinoma. Gold epithelial cells cross "
        "a localized interruption of the myoepithelial layer and basement membrane "
        "into adjacent stroma at lower right. Synthetic illustration without a clinical "
        "scale. Progression from in situ disease is not inevitable.")
    duct = root.find("./*[@id='normal-duct']")
    clip = add(root.find("{*}defs"), "clipPath", id="focal-opening")
    add(clip, "path", d="M0,0H600V900H0Z " + OPENING, clip_rule="evenodd")
    for name in ("myoepithelium", "basement-membrane"):
        duct.find(f"./*[@id='{name}']").set("clip-path", "url(#focal-opening)")
    stromal_changes(duct)
    front = layer(duct, "invasion", "13–17 s • Focal stromal invasion")
    rng = Random(909)
    for i, center in enumerate(SITES):
        cell = add(front, "g", id=f"invading-{i:02}")
        add(cell, "path", d=outline(center, rng), fill=f"url(#focus-{int(i%3 == 1)})",
            stroke="#864445", stroke_width="1.15")
        nucleus = local(cell, center, rng.randint(-35, 65))
        add(nucleus, "ellipse", rx="7.1", ry=round(rng.uniform(5.5, 6.7), 2),
            fill="url(#nucleoplasm)", stroke="#a86552", stroke_width=".7")
        add(nucleus, "circle", cx=rng.randint(-2, 2), cy="-1", r="1.65", fill="#678997")
        add(nucleus, "circle", cx="-3", cy="2", r=".8", fill="#496b8b")
    ET.indent(root)
    return root


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--proof", action="store_true")
    args = parser.parse_args()
    data = ET.tostring(study(), encoding="utf-8") + b"\n"
    if args.check:
        if data != OUTPUT.read_bytes():
            raise SystemExit("TACS candidate differs from generator")
    else:
        OUTPUT.write_bytes(data)
    if args.proof:
        from proof_invasion import render
        from build_invasion import OUTPUT as BASELINE
        render(before=BASELINE, after=OUTPUT,
               labels=[("BASELINE", "Localized invasion"),
                       ("CANDIDATE", "Collagen remodeling"),
                       ("ENLARGED VIEW", "Duct–stroma interface")],
               caption="Synthetic collagen orientation sectors; not measured histology.")
    print(sha256(data).hexdigest())
