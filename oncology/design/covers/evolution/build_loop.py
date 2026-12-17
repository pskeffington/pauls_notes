"""AC-11. Assemble the cover loop from pinned static studies using Python 3.9+."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "evolution.svg"
SVG = "http://www.w3.org/2000/svg"
INK = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG)
ET.register_namespace("inkscape", INK)
PINS = {
    "normal-duct": "e02af433884087b2ba8db9b37dc0a60115d2d468a371cd44651cbfc800b87e44",
    "intraductal": "d8d8740770b700d08282df91ef48d7406bd9a98e935dd1b643575ed8289cd313",
    "in-situ": "144b549710e7b112a4023849382593f67dd8367b116746de887fadc788e67c3b",
    "invasion": "3c593580e57f810469fd10facd1132ffa7f13d91478991ffe23ab966c4f93efd",
    "analysis": "fa7d57c62ae6d207629d451bc4f35157977ce74af0af5a9bdd848a841b61b84f",
}
SECONDS = 24


def source(name):
    data = (HERE / (name + ".svg")).read_bytes()
    if sha256(data).hexdigest() != PINS[name]:
        raise ValueError(f"Review changes to {name} before rebuilding the sequence")
    return ET.fromstring(data)


def find(root, key):
    node = root.find(f".//*[@id='{key}']")
    if node is None:
        raise ValueError(f"Missing layer {key}")
    return node


def assemble():
    studies = {name: source(name) for name in PINS}
    root = studies["analysis"]
    intact = studies["in-situ"]
    root.find("{*}desc").text = (
        "One illustrative course of ductal breast carcinoma. A normal duct develops "
        "a local focus, intraductal expansion, cribriform in situ disease and localized "
        "invasion. Mint lines show synthetic geometry. Progression is not inevitable. "
        "Screen time has no biological scale. Reduced motion shows the final illustration.")
    tracks = {}

    def reveal(key, start, end, reverse=False):
        node = find(root, key)
        low, high = (1, 0) if reverse else (0, 1)
        if reverse:
            node.set("opacity", "0")
        # All layer changes back to the start occur while the duct is invisible.
        tracks[key] = [(0, low), (start, low), (end, high), (23, high), (23.1, low), (24, low)]

    # Keep the final scene as the unanimated fallback. Restore the intact versions
    # while the lesion is confined to the duct. Only these two boundaries and
    # the two repositioned stromal cells need alternate geometry.
    duct = find(root, "normal-duct")
    for key in ("myoepithelium", "basement-membrane"):
        original = deepcopy(find(intact, key))
        for node in original.iter():
            if "id" in node.attrib:
                node.set("id", "intact-" + node.get("id"))
        duct.insert(list(duct).index(find(duct, key))+1, original)
        reveal(key, 13, 13.02)
        reveal("intact-"+key, 13.02, 13.85, True)
    for key, i in (("fibroblasts", 1), ("resident-immune", 0)):
        group = find(duct, key)
        group[i].set("id", key+"-after")
        original = deepcopy(find(intact, key)[i])
        original.set("id", key+"-before")
        group.insert(i, original)
        reveal(key+"-before", 13, 13.9, True)
        reveal(key+"-after", 13, 13.9)

    for i, cell in enumerate(find(duct, "atypia")):
        start = 3 + .22*i
        reveal(cell.get("id"), start, start+.95)
    for cell in find(duct, "expansion"):
        _, row, col = cell.get("id").split("-")
        start = 6 + .58*int(row) + .16*abs(int(col)-3)
        reveal(cell.get("id"), start, start+.95)
    reveal("in-situ-lining", 10, 11.55)
    reveal("cribriform", 10.3, 12.5)
    reveal("periductal-response", 13.45, 16.5)
    for i, cell in enumerate(find(duct, "invasion")):
        start = 13.65 + .2*i
        reveal(cell.get("id"), start, start+.8)
    for i, path in enumerate(find(duct, "illustrative-contours")):
        start = 17 + .4*i
        key = path.get("id")
        reveal(key, start, start+1.1)
        # CSS overrides the presentation attribute. Preserve each contour's tone.
        tracks[key] = [(t, a*float(path.get("opacity"))) for t, a in tracks[key]]
    reveal("nucleus-centers", 19.4, 20.4)
    reveal("proximity-links", 20.1, 21.4)
    tracks["normal-duct"] = [(0, 1), (22, 1), (22.9, 0), (23.2, 0), (24, 1)]
    ET.indent(root)
    return root, tracks


def build():
    root, tracks = assemble()
    rules = ["@media screen and (prefers-reduced-motion: no-preference) {"]
    for i, (key, frames) in enumerate(tracks.items()):
        name = f"stage{i}"
        body = " ".join(f"{100*t/SECONDS:.6f}% {{opacity:{value:g}}}" for t, value in frames)
        rules.append(f"@keyframes {name} {{ {body} }}")
        rules.append(f"#{key} {{animation: {name} {SECONDS}s ease-in-out infinite both}}")
    rules.append("}")
    ET.SubElement(root.find("{*}defs"), f"{{{SVG}}}style").text = "\n".join(rules)
    ET.indent(root)
    return ET.tostring(root, encoding="utf-8") + b"\n"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = build()
    template = (HERE / "preview.template.html").read_bytes()
    if template.count(b"<!--COVER-->") != 1:
        raise ValueError("Expected one cover slot")
    preview = template.replace(b"<!--COVER-->", result)
    for target, data in [(OUTPUT, result), (HERE / "preview.html", preview)]:
        if args.check:
            if data != target.read_bytes():
                raise SystemExit(f"{target.name} differs from the generator")
        else:
            target.write_bytes(data)
    print(OUTPUT.name, len(result), sha256(result).hexdigest())
