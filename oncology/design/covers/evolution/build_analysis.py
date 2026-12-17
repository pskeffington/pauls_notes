"""AC-10. Outline the synthetic AC-09 artwork and link nearby nucleus centers."""
import argparse
from hashlib import sha256
from itertools import combinations
from math import dist
import re
import xml.etree.ElementTree as ET

import contourpy
import numpy as np
from scipy.spatial import cKDTree
from svgpathtools import parse_path

from build_duct import HERE, SVG, add, layer, xy
from build_invasion import OUTPUT as SOURCE

OUTPUT = HERE / "analysis.svg"
PIN = "3c593580e57f810469fd10facd1132ffa7f13d91478991ffe23ab966c4f93efd"
OFFSETS = (7, 13, 20, 28, 37)
LINK_LIMIT = 23
MINT = "#70ead4"


def sample(path):
    curve = parse_path(path.get("d"))
    points = np.concatenate([segment.point(np.arange(32)/32) for segment in curve])
    return np.column_stack((points.real, points.imag))


def outer_lines(duct):
    # The complete underlying duct path is a construction guide. Only the exterior
    # offset loops are drawn, leaving the actual opening untouched.
    paths = [duct.find("./*[@id='basement-membrane']")[0]]
    paths.extend(cell[0] for cell in duct.find("./*[@id='invasion']"))
    points = np.vstack([sample(path) for path in paths])
    x, y = np.arange(601), np.arange(360, 811)
    grid = np.stack(np.meshgrid(x, y), axis=-1)
    distances, _ = cKDTree(points).query(grid)
    contours = contourpy.contour_generator(x=x, y=y, z=distances, name="serial")
    for offset in OFFSETS:
        loops = [line for line in contours.lines(offset) if np.array_equal(line[0], line[-1])]
        outer = max(loops, key=lambda line: np.ptp(line[:, 0]))
        if not ((outer.min(axis=0) < points.min(axis=0)).all() and
                (outer.max(axis=0) > points.max(axis=0)).all()):
            raise ValueError("Exterior offset did not enclose artwork")
        # Resample in drawing units to limit the number of SVG commands.
        length = np.r_[0, np.cumsum(np.linalg.norm(np.diff(outer, axis=0), axis=1))]
        steps = np.linspace(0, length[-1], round(length[-1]/5), endpoint=False)
        yield np.column_stack([np.interp(steps, length, axis) for axis in outer.T])


def smooth(points):
    mid = (points + np.roll(points, -1, axis=0))/2
    return "M" + xy(mid[-1]) + "".join(
        f" Q{xy(p)} {xy(q)}" for p, q in zip(points, mid)) + " Z"


def network(group, duct):
    centers = []
    for cell in duct.find("./*[@id='invasion']"):
        transform = cell.find("{*}g").get("transform")
        coords = re.match(r"translate\(([^)]+)\)", transform).group(1)
        centers.append(tuple(map(float, coords.split(","))))
    edges = layer(group, "proximity-links", "Illustrative proximity links")
    nodes = layer(group, "nucleus-centers", "Drawn nuclear centers")
    for (i, a), (j, b) in combinations(enumerate(centers), 2):
        if dist(a, b) <= LINK_LIMIT:
            add(edges, "path", id=f"link-{i}-{j}", d=f"M{xy(a)} L{xy(b)}",
                stroke="#104050", stroke_width="2.6", opacity=".76")
            add(edges, "path", d=f"M{xy(a)} L{xy(b)}", stroke="#afffe7", stroke_width="1.05")
    for i, (x, y) in enumerate(centers):
        add(nodes, "circle", id=f"center-{i}", cx=x, cy=y, r="2.8",
            fill=MINT, stroke="#083240", stroke_width="1.1")


def study():
    ET.register_namespace("", SVG)
    raw = SOURCE.read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("Recheck contours and center coordinates against AC-09.")
    root = ET.fromstring(raw)
    duct = root.find("./*[@id='normal-duct']")
    group = layer(duct, "analysis", "17–22 s • Illustrative geometry")
    add(group, "desc").text = (
        "Mint curves follow the drawing. Links connect nearby synthetic nuclear centers. "
        "No patient measurements, oxygen levels, risk estimates or clinical margins.")
    contours = layer(group, "illustrative-contours", "Exterior offsets in SVG units")
    for i, points in enumerate(outer_lines(duct)):
        add(contours, "path", id=f"offset-{OFFSETS[i]}", d=smooth(points), fill="none",
            stroke=MINT, stroke_width=(1.9, 1.25, 1.15, 1, .95)[i],
            opacity=(.94, .76, .6, .46, .33)[i])
    network(group, duct)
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
            raise SystemExit("AC-10 differs from generator")
    else:
        OUTPUT.write_bytes(data)
    if args.proof:
        from proof_invasion import render
        render(SOURCE, OUTPUT, [("13–17 s", "Localized invasion"),
                                ("17–22 s", "Computational overlay"),
                                ("ENLARGED VIEW", "Nuclear proximity")],
               "Mint contours follow the artwork. Links show proximity in the drawing. All geometry is illustrative.")
    print(sha256(data).hexdigest())
