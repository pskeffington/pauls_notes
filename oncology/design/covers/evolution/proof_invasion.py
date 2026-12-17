"""Compose a comparison from the two standalone SVGs without editing either."""
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

from build_duct import HERE, SVG, add
from build_invasion import SOURCE, OUTPUT


def render():
    sheet = ET.Element(f"{{{SVG}}}svg", width="1500", height="570", viewBox="0 0 1500 570")
    add(sheet, "rect", width=1500, height=570, fill="#092335")
    defs = add(sheet, "defs")
    for source, prefix in [(SOURCE, "prior"), (OUTPUT, "current")]:
        root = ET.parse(source).getroot()
        duct = root.find("./*[@id='normal-duct']")
        for node in root.iter():
            if "id" in node.attrib:
                node.set("id", prefix+"-"+node.get("id"))
            for k, v in node.items():
                if v.startswith("url(#"):
                    node.set(k, v.replace("url(#", "url(#"+prefix+"-"))
        defs.extend(root.find("{*}defs"))
        defs.append(duct)

    def text(x, y, value, size, color="#fff9ea"):
        add(sheet, "text", x=x, y=y, fill=color, font_weight=700, font_size=size,
            font_family="Liberation Sans, Arial, sans-serif").text = value

    panels = [("10–13 s", "Ductal carcinoma in situ", "prior"),
              ("13–17 s", "Localized invasion", "current"),
              ("ENLARGED VIEW", "Duct–stroma interface", "current")]
    for i, (time, title, prefix) in enumerate(panels):
        x = i*500
        text(x+30, 41, time, 18, "#70ead4")
        text(x+29, 82, title, 30)
        clip = add(defs, "clipPath", id=f"panel-{i}")
        add(clip, "rect", x=x+1, y=108, width=498, height=395)
        pane = add(sheet, "g", clip_path=f"url(#panel-{i})")
        transform = f"translate({x-10} -198) scale(.86)" if i < 2 else "translate(151 -1170) scale(2.25)"
        add(pane, "use", transform=transform).set("{http://www.w3.org/1999/xlink}href", "#"+prefix+"-normal-duct")
        if i:
            add(sheet, "path", d=f"M{x},25v478", stroke="#395667")
    text(30, 545, "Gold cells extend through a focal gap in the cream basement membrane. This sequence illustrates one possible course.", 19, "#b7d8dc")
    with TemporaryDirectory() as work:
        path = Path(work) / "sheet.svg"
        ET.ElementTree(sheet).write(path, encoding="utf-8")
        subprocess.run(["inkscape", str(path), "-o", str(HERE / "invasion-proof.png")], check=True)
