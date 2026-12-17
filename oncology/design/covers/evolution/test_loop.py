"""AC-11. Evaluate the emitted CSS independently of a browser clock."""
import re
import unittest
import xml.etree.ElementTree as ET

from PIL import ImageChops

from build_loop import HERE, OUTPUT, PINS, build, find, source
from render_loop import opacity, rasterizer, sampler, timeline


class Loop(unittest.TestCase):
    def test_assets(self):
        data = OUTPUT.read_bytes()
        self.assertEqual(data, build())
        self.assertIn(data, (HERE / "preview.html").read_bytes())
        root = ET.fromstring(data)
        ids = [e.get("id") for e in root.iter() if e.get("id")]
        self.assertEqual(len(set(ids)), len(ids))
        self.assertNotRegex(data, rb"(?i)<!DOCTYPE|<(?:script|foreignObject|image)|[\s:]href=|\son\w+=|url\((?!#)")
        self.assertTrue(set(re.findall(r"url\(#([^)]+)\)", data.decode())) <= set(ids))
        original = source("analysis")
        for key in ("Ground", "light", "applied", "computational", "oncology", "Subtitle", "Author", "guides"):
            self.assertEqual(ET.tostring(find(root, key)), ET.tostring(find(original, key)))
        css = root.find(".//{*}style").text
        self.assertTrue(css.startswith("@media screen and (prefers-reduced-motion: no-preference) {"))
        self.assertEqual(css.count("{"), css.count("}"))
        self.assertEqual(css.count("@keyframes"), 62)

    def test_schedule(self):
        root, tracks = timeline()
        duct = find(root, "normal-duct")
        targets = {e.get("id") for e in duct.iter()}
        self.assertTrue(set(tracks) <= targets)
        for key, frames in tracks.items():
            self.assertEqual(frames[0][0], 0)
            self.assertEqual(frames[-1][0], 24)
            self.assertEqual(frames[0][1], frames[-1][1])
            self.assertTrue(all(a[0] < b[0] for a, b in zip(frames, frames[1:])))
            self.assertTrue(all(0 <= value <= 1 for _, value in frames))
            if key != "normal-duct":
                self.assertEqual(opacity(frames, 22), opacity(frames, 23))
                self.assertEqual(opacity(frames, 23.15), opacity(frames, 0))
        for t in (22.95, 23, 23.05, 23.15):
            self.assertEqual(opacity(tracks["normal-duct"], t), 0)
        for t in (0, 3, 6, 10, 13, 17, 22, 23.7):
            for frames in tracks.values():
                self.assertAlmostEqual(opacity(frames, t), opacity(frames, t+24), places=6)

    def test_pixels(self):
        render = rasterizer()
        sample = sampler()
        expected = [render((HERE / (name+".svg")).read_bytes()) for name in PINS]
        focus = source("intraductal")
        find(focus, "expansion").set("display", "none")
        expected.insert(1, render(ET.tostring(focus)))
        for t, image in zip((1, 5.8, 9.95, 12.9, 16.9, 21.8), expected):
            self.assertIsNone(ImageChops.difference(render(sample(t)), image).getbbox(), t)
        fallback, _ = timeline()
        self.assertIsNone(ImageChops.difference(render(ET.tostring(fallback)), expected[-1]).getbbox())
        self.assertEqual(sample(0), sample(24))
        for t in (3.7, 7.5, 11.3, 13.5, 15.8, 18.2, 20.5, 23.05):
            diff = ImageChops.difference(render(sample(t)), expected[0])
            self.assertIsNone(diff.crop((0, 0, 600, 360)).getbbox(), t)
            self.assertIsNone(diff.crop((0, 810, 600, 900)).getbbox(), t)
