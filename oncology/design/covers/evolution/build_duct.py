"""Build the AC-06 cover study from the unchanged R03 master (Python 3.9+)."""
import argparse
from hashlib import sha256
from math import atan2, cos, degrees, sin, tau
from pathlib import Path
from random import Random
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
MASTER = HERE.parent / "applied-computational-oncology.svg"
PIN = "45d7defa7a10d8eede1793ecccb5952d7a3300cef63c6ac2addbd7ab945c6848"
OUTPUT = HERE / "normal-duct.svg"
SVG = "http://www.w3.org/2000/svg"
INK = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG)
ET.register_namespace("inkscape", INK)


def add(parent, tag, **attrs):
    return ET.SubElement(parent, f"{{{SVG}}}{tag}", {
        key.replace("_", "-"): str(value) for key, value in attrs.items()
    })


def layer(parent, name, label):
    group = add(parent, "g", id=name)
    group.set(f"{{{INK}}}groupmode", "layer")
    group.set(f"{{{INK}}}label", label)
    return group


def point(t, depth):
    """Shared duct coordinates. Depth 0 is the membrane, positive points outward."""
    radius = (1 + .078*cos(3*t + .5) + .052*sin(4*t - .65)
              + .031*cos(6*t + .9) + .014*sin(9*t - .3))
    x = (191*radius + depth)*cos(t)
    y = (151*radius + depth)*sin(t)
    return 299 + .981*x + .194*y, 580 - .194*x + .981*y


def apical(t):
    return -58 + 4*cos(3*t - .3) + 2.5*sin(7*t) + 2*cos(11*t + .4)


def basal(t):
    return -17 + 2*sin(9*t + 1) - 1.6*cos(14*t)


def xy(pt):
    return f"{pt[0]:.2f},{pt[1]:.2f}"


def contour(depth, count=128):
    """Closed smooth Catmull-Rom contour expressed as cubic Béziers."""
    pts = [point(i*tau/count, depth(i*tau/count)) for i in range(count)]
    path = ["M" + xy(pts[0])]
    for i in range(count):
        a, b, c, d = (pts[j % count] for j in range(i-1, i+3))
        u = [v + (w-z)/6 for z, v, w in zip(a, b, c)]
        v = [w - (z-v)/6 for v, w, z in zip(b, c, d)]
        path.append(f"C{xy(u)} {xy(v)} {xy(c)}")
    return " ".join(path) + " Z"


def gradients(defs):
    palettes = {
        "duct-fluid": ("#0a293c", "#0c3646", "#115363"),
        "cytoplasm-0": ("#b0f7df", "#63dcca", "#2facaa"),
        "cytoplasm-1": ("#87ecd4", "#51cdbc", "#249b9f"),
        "cytoplasm-2": ("#b9fae2", "#7fe2d0", "#45b9b8"),
        "cytoplasm-3": ("#88e7cb", "#54c8b5", "#2eacac"),
        "nucleoplasm": ("#295677", "#183950", "#102d48"),
        "myo-0": ("#ffbe91", "#ee9577", "#b96259"),
        "myo-1": ("#ffc598", "#efa77e", "#c6735b"),
    }
    for name, colors in palettes.items():
        gradient = add(defs, "radialGradient", id=name, cx=".43", cy=".4", r=".66")
        for pos, color in zip((0, .6, 1), colors):
            add(gradient, "stop", offset=pos, stop_color=color)
    fibers = add(defs, "linearGradient", id="fiber-ink", gradientUnits="userSpaceOnUse",
                 x1=0, y1=359, x2=0, y2=806)
    for pos, opacity in ((0, 0), (.18, .85), (.54, 1), (.82, .85), (1, 0)):
        add(fibers, "stop", offset=pos, stop_color="#73cece", stop_opacity=opacity)


def tangent(t, depth):
    a, b = point(t-.005, depth), point(t+.005, depth)
    return degrees(atan2(b[1]-a[1], b[0]-a[0]))


def local(parent, center, angle):
    return add(parent, "g", transform=f"translate({xy(center)}) rotate({angle:.2f})")


def stroma(group, defs, membrane):
    exterior = add(defs, "clipPath", id="outside-duct")
    add(exterior, "path", d="M0,359H600V806H0Z " + membrane, clip_rule="evenodd")
    tissue = layer(group, "stroma", "Stroma")
    collagen = layer(tissue, "collagen", "Collagen bundles")
    collagen.set("clip-path", "url(#outside-duct)")
    rng = Random(608)
    # Bundles drift apart and converge across the field of view.
    bundles = [
        (-25, 466, 176, 321, 366, 480, 630, 328),
        (-35, 430, 218, 523, 330, 226, 640, 486),
        (-25, 578, 112, 405, 142, 471, 312, 318),
        (-20, 743, 154, 535, 21, 501, 222, 373),
        (-36, 601, 133, 554, 138, 323, 391, 355),
        (321, 368, 589, 407, 452, 547, 644, 591),
        (243, 370, 483, 496, 542, 353, 634, 541),
        (415, 350, 619, 484, 397, 703, 636, 655),
        (651, 448, 483, 601, 593, 746, 358, 824),
        (651, 595, 476, 643, 461, 806, 178, 843),
        (641, 705, 420, 640, 423, 824, 102, 755),
        (-33, 701, 161, 669, 277, 833, 489, 709),
        (-45, 565, 190, 627, 76, 797, 302, 810),
        (10, 819, 192, 658, 277, 768, 385, 823),
        (-29, 524, 144, 599, -10, 718, 179, 824),
    ]
    for coords in bundles:
        slope = [rng.uniform(-6.8, 6.8) for _ in coords]
        for j in range(-4, 5):
            pts = [v + j*s + rng.uniform(-8, 8) for v, s in zip(coords, slope)]
            p, q, r, s = [xy(pt) for pt in zip(pts[::2], pts[1::2])]
            add(collagen, "path", d=f"M{p} C{q} {r} {s}", fill="none",
                stroke="url(#fiber-ink)", stroke_width=rng.choice([.65, .8, 1, 1.4, 2.2]),
                opacity=round(rng.uniform(.07, .28), 2))
    spindles = layer(tissue, "fibroblasts", "Stromal fibroblasts")
    for t, d, tilt in [(.21, 28, -22), (.68, 52, 26), (1.13, 29, -14),
                       (1.88, 36, 19), (2.37, 57, -4), (2.81, 21, 14),
                       (3.29, 60, -21), (3.69, 27, 17), (4.19, 32, -6),
                       (4.94, 22, 12), (5.56, 44, -26), (6.02, 73, 21)]:
        cell = local(spindles, point(t, d), tangent(t, d) + tilt)
        add(cell, "path", d="M-36,5 Q-18,0 -9,-3 C2,-9 13,-2 32,-6 "
            "Q16,-1 10,3 C-4,11 -9,-3 -36,5Z", fill="#579da6", opacity=".72")
        add(cell, "ellipse", rx="8.1", ry="2.9", fill="#1b3d51", transform="rotate(-4)")
    immune = layer(tissue, "resident-immune", "Scattered immune cells")
    for t, d in [(.53, 36), (1.38, 20), (2.06, 19), (2.7, 48),
                 (3.21, 29), (3.95, 52), (5.27, 36), (5.93, 32)]:
        cell = local(immune, point(t, d), degrees(t))
        add(cell, "circle", r="6.6", fill="#869eca")
        add(cell, "circle", cx="-.55", cy=".45", r="4.8", fill="#2a4067")
        add(cell, "circle", cx="1.35", cy="1.2", r="1.25", fill="#576691")


def cell_ring(group, outer=False):
    rng = Random(872 if outer else 427)
    if outer:
        ring = layer(group, "myoepithelium", "Outer myoepithelial cells")
        count, prefix = 24, "myo"
    else:
        ring = layer(group, "luminal-epithelium", "Polarized luminal epithelium")
        count, prefix = 32, "luminal"
    # A darker continuous layer under the cell borders keeps narrow seams legible.
    inner, edge = (basal, lambda t: -2) if outer else (apical, basal)
    add(ring, "path", d=contour(inner) + " " + contour(edge), fill_rule="evenodd",
        fill="#8b494a" if outer else "#145260")
    step = tau/count
    edges = [(i + rng.uniform(-.10, .10))*step for i in range(count)]
    for i, start in enumerate(edges):
        end = edges[i+1] if i+1 < count else edges[0] + tau
        width = end-start
        cell = add(ring, "g", id=f"{prefix}-{i+1:02d}")

        def position(u, v):
            t = start + u*width
            a, b = (basal(t), -3) if outer else (apical(t), basal(t))
            return point(t, a + (b-a)*v)

        def p(u, v):
            return xy(position(u, v))

        # In local coordinates, u goes around the duct, v goes out into tissue.
        if outer:
            paint = f"myo-{rng.randrange(2)}"
            path = (f"M{p(.006,.59)} C{p(.09,.03)} {p(.23,-.04)} {p(.5,.04)} "
                    f"C{p(.69,.04)} {p(.965,-.08)} {p(.994,.59)} "
                    f"C{p(.96,1.07)} {p(.67,.97)} {p(.5,.99)} "
                    f"C{p(.33,1.01)} {p(.025,1.05)} {p(.006,.59)}Z")
            add(cell, "path", d=path, fill=f"url(#{paint})", stroke="#8b494a",
                stroke_width=".68")
            nuc = local(cell, position(.50, .50), tangent(start+.5*width, -10))
            add(nuc, "ellipse", rx=rng.randint(9, 12), ry="3.25", fill="#603c51")
            add(nuc, "ellipse", cx="-2", cy="-.3", rx="4", ry="1.25", fill="#965867")
            continue

        paint = f"cytoplasm-{rng.randrange(4)}"
        path = (f"M{p(.025,.20)} Q{p(.02,.015)} {p(.20,.015)} "
                f"Q{p(.54,-.058)} {p(.81,.014)} Q{p(.99,.02)} {p(.975,.20)} "
                f"C{p(.94,.5)} {p(.99,.70)} {p(.96,.87)} "
                f"Q{p(.94,1.0)} {p(.7,.98)} Q{p(.47,1.01)} {p(.22,.98)} "
                f"Q{p(.015,.97)} {p(.035,.82)} Q{p(.04,.49)} {p(.025,.20)}Z")
        add(cell, "path", d=path, fill=f"url(#{paint})", stroke="#0b4c57", stroke_width=".95")
        add(cell, "path", d=f"M{p(.16,.085)} Q{p(.47,-.02)} {p(.83,.08)}",
            stroke="#d5ffea", stroke_width="1.45", stroke_linecap="round", fill="none")
        center = position(rng.uniform(.45, .55), rng.uniform(.54, .65))
        nuc = local(cell, center, degrees(start+.5*width)-11 + rng.uniform(-11, 11))
        add(nuc, "ellipse", rx=round(rng.uniform(9.4, 10.6), 2),
            ry=round(rng.uniform(7.2, 8.5), 2), fill="url(#nucleoplasm)",
            stroke="#218487", stroke_width=".9")
        add(nuc, "circle", cx=rng.randint(-3, 3), cy="-1", r="1.94", fill="#42778c")
        for k in range(4):
            t = k*1.57 + rng.random()
            add(nuc, "circle", cx=round(6.8*cos(t), 2), cy=round(5*sin(t), 2),
                r=".78", fill="#446d86")
        for u in (.26, .43, .70):
            x, y = position(u, rng.uniform(.16, .28))
            add(cell, "circle", cx=round(x, 2), cy=round(y, 2),
                r=round(rng.uniform(.48, 1.16), 2), fill="#dcffdc", opacity=".4")


def build():
    raw = MASTER.read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("R03 master changed. Review the artwork and layer IDs before rebuilding.")
    root = ET.fromstring(raw)
    root.find(f"{{{SVG}}}desc").text = (
        "Normal breast duct in transverse section. Mint epithelial cells surround an open "
        "lumen. A coral myoepithelial layer lies inside the pale basement membrane. "
        "Stromal fibers and cells lie outside. Synthetic illustration with no clinical "
        "measurements or scale. Anatomy references in storyboard.md, S6–S8."
    )
    for name in "outline core fragments transition quiescent rim nuclei detail".split():
        root.remove(root.find(f"./*[@id='{name}']"))
    defs = root.find(f"{{{SVG}}}defs")
    gradients(defs)
    duct = layer(root, "normal-duct", "Normal mammary duct")
    root.remove(duct)
    root.insert(list(root).index(root.find("./*[@id='applied']")), duct)
    membrane = contour(lambda t: 0)
    stroma(duct, defs, membrane)
    lumen = layer(duct, "lumen", "Open duct lumen")
    add(lumen, "path", d=contour(apical), fill="url(#duct-fluid)")
    cell_ring(duct)
    cell_ring(duct, outer=True)
    band = layer(duct, "basement-membrane", "Continuous basement membrane")
    add(band, "path", d=membrane, stroke="#ffdeae", stroke_width="3.1", fill="none")
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="utf-8") + b"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare without writing")
    data = build()
    if parser.parse_args().check:
        if OUTPUT.read_bytes() != data:
            raise SystemExit("normal-duct.svg differs from build_duct.py")
    else:
        OUTPUT.write_bytes(data)
    print(f"{OUTPUT.name}  {len(data)} bytes  sha256 {sha256(data).hexdigest()}")
