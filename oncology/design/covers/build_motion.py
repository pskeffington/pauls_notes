"""Build the standalone cover with Python 3.9+ and no external packages."""
from hashlib import sha256
from pathlib import Path
import xml.etree.ElementTree as ET

SOURCE = Path(__file__).with_name("applied-computational-oncology.svg")
OUTPUT = SOURCE.with_suffix(".motion.svg")
PIN = "45d7defa7a10d8eede1793ecccb5952d7a3300cef63c6ac2addbd7ab945c6848"
SVG = "http://www.w3.org/2000/svg"
INK = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG)
ET.register_namespace("inkscape", INK)
LAYERS = "Ground light outline core fragments transition quiescent rim nuclei detail applied computational oncology Subtitle Author guides".split()


def area(poly):
    points = [tuple(map(float, p.split(","))) for p in poly.get("points").split()]
    return abs(sum(x*v - y*u for (x, y), (u, v) in zip(points, points[1:] + points[:1]))) / 2


def loop_css(key, base, peak, start, duration):
    a, b = float(start), float(duration)
    return [f"@keyframes {key} {{0%,{a/4.8*100:.6f}% {{opacity:{base}}} {(a+b/2)/4.8*100:.6f}% {{opacity:{peak}}} {(a+b)/4.8*100:.6f}%,100% {{opacity:{base}}}}}",
            f"#{key} {{animation:{key} 4.8s ease-in-out infinite}}"]


def build(data):
    if sha256(data).hexdigest() != PIN:
        raise ValueError("R03 fingerprint changed. Review source before rebuilding.")
    root = ET.fromstring(data)
    layers = {g.get("id"): g for g in root.findall(f"{{{SVG}}}g")}
    if list(layers) != LAYERS or layers["guides"].get("style") != "display:none":
        raise ValueError("Unexpected layers or guide visibility")
    for key, count in dict(outline=13, rim=245, quiescent=219, transition=52, nuclei=516).items():
        if len(layers[key]) != count:
            raise ValueError(key)
    defs = root.find(f"{{{SVG}}}defs")
    css = ["@media (prefers-reduced-motion: no-preference) {"]
    curves = sorted(layers["outline"], key=area, reverse=True)
    for i, curve in enumerate(curves):
        key = f"curve{i}"
        curve.set("id", key)
        peak = float(curve.get("opacity")) + .18
        css.extend(loop_css(key, curve.get("opacity"), f"{peak:.3f}", (4+i)/10, .6))
    # Reuse the source silhouettes below intact nuclei, without copying path data.
    for key, color, peak, start in [
        ("rim", "#adffdf", ".08", "2"),
        ("quiescent", "#adffdf", ".06", "2.6"),
        ("transition", "#ffc397", ".06", "3.2"),
    ]:
        filt = ET.SubElement(defs, "filter", id=key+"Tint")
        ET.SubElement(filt, "feFlood", {"flood-color": color})
        ET.SubElement(filt, "feComposite", in2="SourceAlpha", operator="in")
        name = key+"Cue"
        overlay = ET.Element("use", id=name, href="#"+key, opacity="0",
                             filter=f"url(#{key}Tint)")
        root.insert(list(root).index(layers["nuclei"]), overlay)
        css.extend(loop_css(name, "0", peak, start, .9))
    css.append("}")
    ET.SubElement(defs, "style").text = "\n".join(css)
    ids = [e.get("id") for e in root.iter() if "id" in e.attrib]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate SVG ID")
    ET.indent(root)
    return ET.tostring(root, encoding="utf-8") + b"\n"


if __name__ == "__main__":
    result = build(SOURCE.read_bytes())
    if OUTPUT.is_symlink() or (OUTPUT.exists() and OUTPUT.samefile(SOURCE)):
        raise ValueError("Unsafe output alias")
    OUTPUT.write_bytes(result)
    print(sha256(result).hexdigest(), OUTPUT.name)
