"""Build the AC-07 editable study and optionally a three-frame review sheet."""
import argparse
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from random import Random
import subprocess
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

from build_duct import HERE, OUTPUT, SVG, add, layer, local, xy

STUDY = HERE / "intraductal.svg"
PIN = "e02af433884087b2ba8db9b37dc0a60115d2d468a371cd44651cbfc800b87e44"
# Centers follow the upper luminal surface. One empty site leaves a secondary space.
SITES = [
    [(222, 519), (244, 515), (267, 513), (290, 513), (312, 508), (334, 503), (354, 513)],
    [(230, 539), (255, 532), (278, 533), (301, 529), (324, 524), (346, 526), (369, 530)],
    [(245, 555), (265, 550), (289, 551), (311, 547), (334, 546), (355, 546)],
    [(254, 573), (278, 574), (302, 567), (325, 566), (349, 567)],
    [(269, 591), (293, 591), (316, 590)],
]
FOCUS = {(0, 2), (0, 3), (0, 4), (1, 2)}
GAP = (2, 2)


def tile(center):
    """Clip a rounded cell to its nearest-neighbor region in the focus."""
    x, y = center
    corners = [(x+dx, y+dy) for dx, dy in
               [(-12,-6), (-7,-12), (6,-12), (12,-6), (12,7), (6,12), (-6,12), (-12,6)]]
    for row in SITES:
        for u, v in row:
            if (u, v) == center:
                continue

            def side(p):
                return (p[0]-(x+u)/2)*(u-x) + (p[1]-(y+v)/2)*(v-y)

            clipped = []
            for a, b in zip(corners, corners[1:]+corners[:1]):
                da, db = side(a), side(b)
                if da <= 0:
                    clipped.append(a)
                if (da <= 0) != (db <= 0):
                    clipped.append(tuple(m+(n-m)*da/(da-db) for m, n in zip(a, b)))
            corners = clipped

    def inset(a, b):
        return xy([.66*m + .325*n + .015*z for m, n, z in zip(a, b, center)])

    commands = ["M" + inset(corners[0], corners[-1])]
    for i, a in enumerate(corners):
        b = corners[(i+1) % len(corners)]
        commands.append(f"Q{xy(a)} {inset(a, b)} L{inset(b, a)}")
    return " ".join(commands) + " Z"


def study():
    ET.register_namespace("", SVG)
    raw = OUTPUT.read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("Review the apical coordinates against the changed AC-06 source.")
    root = ET.fromstring(raw)
    root.find(f"{{{SVG}}}desc").text = (
        "Illustrative partial filling of a breast duct. Gold marks a local epithelial "
        "proliferation inside the intact outer layers. Colors do not establish lineage, "
        "mutation or diagnosis. One possible sequence, with no biological time scale.")
    defs = root.find(f"{{{SVG}}}defs")
    for index, colors in enumerate([("#ffe7a3", "#eba554"), ("#ffd595", "#de8350")]):
        gradient = add(defs, "radialGradient", id=f"focus-{index}", r=".68")
        for offset, color in enumerate(colors):
            add(gradient, "stop", offset=offset, stop_color=color)
    duct = root.find("./*[@id='normal-duct']")
    atypia = layer(duct, "atypia", "03–06 s • Localized epithelial atypia")
    expansion = layer(duct, "expansion", "06–10 s • Intraductal expansion")
    # Overlays cover the original cells exactly. Hiding both restores AC-06.
    for i in range(23, 27):
        cell = deepcopy(duct.find(f".//*[@id='luminal-{i}']"))
        cell.set("id", f"focus-base-{i}")
        cell[0].set("fill", "url(#focus-0)")
        cell[0].set("stroke", "#784a45")
        cell[1].set("stroke", "none")
        nucleus = cell.find("{*}g")[0]
        nucleus.attrib.update(rx="10.2", ry="9.1", stroke="#a66a54")
        atypia.append(cell)
    for i, row in enumerate(SITES):
        for j, center in enumerate(row):
            if (i, j) == GAP:
                continue
            path = tile(center)
            rng = Random(i*100+j)
            cell = add(atypia if (i, j) in FOCUS else expansion, "g", id=f"focus-{i}-{j}")
            tone = int(i >= 1 and j >= 4)
            add(cell, "path", d=path, fill=f"url(#focus-{tone})",
                stroke="#754145", stroke_width="1.2")
            nucleus = local(cell, center, rng.randint(-34, 34))
            add(nucleus, "ellipse", rx="7.6", ry=round(rng.uniform(6.4, 7.1), 2),
                fill="url(#nucleoplasm)", stroke="#aa6553", stroke_width=".7")
            add(nucleus, "circle", cx=rng.randint(-3, 3), cy="-1", r="1.65", fill="#678997")
            add(nucleus, "circle", cx="-3", cy="2", r=".8", fill="#496b8b")
    ET.indent(root, space="  ")
    return root


def proof(root):
    frames = [("0–3 s", "Normal duct"), ("3–6 s", "Localized atypia"),
              ("6–10 s", "Intraductal expansion")]
    name = "intraductal-proof.png"
    if root.find(".//*[@id='in-situ']") is not None:
        frames.append(("10–13 s", "DCIS · Cribriform pattern"))
        name = "in-situ-proof.png"
    width = len(frames)*500
    sheet = ET.Element(f"{{{SVG}}}svg", width=str(width), height="560", viewBox=f"0 0 {width} 560")
    add(sheet, "rect", width=width, height=560, fill="#092335")
    sheet.append(root.find("{*}defs"))
    defs = sheet.find("{*}defs")
    duct = root.find("./*[@id='normal-duct']")
    defs.extend(duct)
    link = "{http://www.w3.org/1999/xlink}href"

    def text(x, y, value, size, ink="#fff9ea"):
        add(sheet, "text", x=x, y=y, fill=ink, font_size=size, font_weight="bold",
            font_family="Liberation Sans, Arial, sans-serif").text = value

    for i, (time, label) in enumerate(frames):
        x = i*500
        clip = add(defs, "clipPath", id=f"pane-{i}")
        add(clip, "rect", x=x+1, y=103, width=498, height=401)
        panel = add(sheet, "g", clip_path=f"url(#pane-{i})")
        group = add(panel, "g", transform=f"translate({x-26} -232) scale(.92)")
        for item in duct:
            first_frame = {"atypia": 1, "expansion": 2, "in-situ": 3}
            if first_frame.get(item.get("id"), 0) > i:
                continue
            add(group, "use").set(link, "#"+item.get("id"))
        text(x+36, 41, time, 19, "#70ead4")
        text(x+35, 80, label, 29)
        if i:
            add(sheet, "path", d=f"M{x},27v460", stroke="#305363")
    text(35, 535, "One possible sequence   /   Gold marks the illustrated focus. Timing is schematic.", 18, "#b2cdd3")
    with TemporaryDirectory() as temp:
        path = Path(temp) / "proof.svg"
        ET.ElementTree(sheet).write(path, encoding="utf-8")
        subprocess.run(["inkscape", str(path), "-o", str(HERE / name)], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proof", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = study()
    data = ET.tostring(root, encoding="utf-8") + b"\n"
    if args.check:
        if data != STUDY.read_bytes():
            raise SystemExit("Study differs from generator")
    else:
        STUDY.write_bytes(data)
    if args.proof:
        proof(root)
    print(sha256(data).hexdigest())
