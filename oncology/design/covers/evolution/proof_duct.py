"""Render an annotated AC-06 comparison with Inkscape. The cover stays label-free."""
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

from build_duct import HERE, OUTPUT, SVG, add

XLINK = "http://www.w3.org/1999/xlink"
ET.register_namespace("xlink", XLINK)


def sheet():
    root = ET.Element(f"{{{SVG}}}svg", width="1340", height="640", viewBox="0 0 1340 640")
    cover = ET.parse(OUTPUT).getroot()
    defs = cover.find(f"{{{SVG}}}defs")
    root.append(defs)
    master = add(defs, "g", id="study")
    master.extend(cover.findall(f"{{{SVG}}}g"))
    add(root, "rect", width="1340", height="640", fill="#092335")
    add(root, "rect", width="450", height="640", fill="#e4e7df")
    add(root, "use", transform="translate(36 36.5) scale(.63)").set(f"{{{XLINK}}}href", "#study")
    clip = add(defs, "clipPath", id="window")
    add(clip, "rect", x="450", y="125", width="624", height="479")
    detail = add(root, "g", clip_path="url(#window)")
    for name in ("light", "normal-duct"):
        add(detail, "use", transform="translate(450 -238) scale(1.04)").set(
            f"{{{XLINK}}}href", "#"+name)

    fade = add(defs, "linearGradient", id="fade")
    for pos, opacity in ((0, 0), (1, 1)):
        add(fade, "stop", offset=pos, stop_color="#092335", stop_opacity=opacity)
    add(root, "rect", x="976", y="125", width="100", height="480", fill="url(#fade)")

    def label(x, y, text, size, color="#fff9ea", weight=400, tracking=0):
        add(root, "text", x=x, y=y, font_family="Liberation Sans, Arial, sans-serif",
            font_size=size, fill=color, font_weight=weight, letter_spacing=tracking).text = text

    label(498, 55, "OPENING FRAME    /    0–3 s", 15, "#70ead4", 700, 2)
    label(497, 100, "Normal mammary duct", 36, weight=700)
    label(738, 371, "Lumen", 19)
    # Points in the source cover's 600 x 900 coordinate system.
    labels = [
        (444, 422, 174, "Stroma", "#99cfdb"),
        (440, 479, 264, "Myoepithelial cells", "#ffb88c"),
        (444, 584, 413, "Luminal epithelium", "#82ebd4"),
        (410, 683, 509, "Basement membrane", "#ffdfae"),
    ]
    for x, y, line_y, caption, color in labels:
        cx, cy = round(450+1.04*x, 2), round(-238+1.04*y, 2)
        line = f"M{cx},{cy} L1017,{line_y} H1055"
        for ink, width in (("#092335", 4), (color, 1.3)):
            add(root, "path", d=line, stroke=ink, stroke_width=width, fill="none")
        add(root, "circle", cx=cx, cy=cy, r=4.5, fill=color, stroke="#092335", stroke_width=1.6)
        label(1068, line_y+6, caption, 21, color, 700)
    label(498, 613, "Illustrative cross-section  ·  Colors and proportions are schematic.", 16, "#a7c6cc")
    return ET.ElementTree(root)


if __name__ == "__main__":
    with TemporaryDirectory() as work:
        path = Path(work) / "sheet.svg"
        sheet().write(path, encoding="utf-8")
        subprocess.run(["inkscape", str(path), "-w", "1340", "-o", str(HERE / "normal-duct-proof.png")],
                       check=True)
