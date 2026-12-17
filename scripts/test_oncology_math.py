"""Independent arithmetic regression and negative-case checks for CO-05."""
import importlib.util
import hashlib
import json
import math
from pathlib import Path
import re
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "oncology/examples/oncology_math.py"
SPEC = importlib.util.spec_from_file_location("oncology_math", SOURCE)
lab = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lab)


def _strip_inline_code(text):
    """Blank CommonMark code spans while preserving source offsets/newlines."""
    tick = chr(96)
    result = []
    i = 0
    while i < len(text):
        if text[i] != tick:
            result.append(text[i])
            i += 1
            continue
        end = i
        while end < len(text) and text[end] == tick:
            end += 1
        width = end - i
        search = end
        while True:
            close = text.find(tick * width, search)
            if close < 0:
                result.append(text[i:end])
                i = end
                break
            exact = ((close == 0 or text[close - 1] != tick)
                     and (close + width == len(text)
                          or text[close + width] != tick))
            if exact:
                result.extend("\n" if char == "\n" else " "
                              for char in text[i:close + width])
                i = close + width
                break
            search = close + width
    return "".join(result)


def _strip_fenced_code(text):
    """Blank fenced code but expose GitHub math fences as display math."""
    tick = chr(96)
    visible = []
    fence = None
    for line in text.splitlines():
        stripped = line.lstrip()
        marker = tick if stripped.startswith(tick * 3) else "~" if stripped.startswith("~~~") else None
        if marker:
            width = len(stripped) - len(stripped.lstrip(marker))
            if fence is None:
                info = stripped[width:].strip().split(maxsplit=1)
                is_math = bool(info and info[0].lower() == "math")
                fence = (marker, width, is_math)
                if is_math:
                    visible.append("$$")
            elif marker == fence[0] and width >= fence[1]:
                if fence[2]:
                    visible.append("$$")
                fence = None
            continue
        if fence is None:
            visible.append(line)
        elif fence[2]:
            visible.append(line)
    return "\n".join(visible)


def _documentation_sources(root):
    suffixes = {".md", ".markdown", ".rmd", ".qmd", ".tex"}
    ignored = {".git", "node_modules", "target", ".venv", "venv"}
    return [
        path for path in root.rglob("*")
        if path.is_file() and path.suffix.lower() in suffixes
        and not ignored.intersection(path.parts)
    ]


def _prose_math_files(root):
    suffixes = {".md", ".markdown", ".rmd", ".qmd"}
    marker = re.compile(r"(?<!\\)\$\$|(?<!\\)\$(?!\$)")
    return {
        path.relative_to(root).as_posix()
        for path in _documentation_sources(root)
        if path.suffix.lower() in suffixes
        and marker.search(_strip_inline_code(_strip_fenced_code(path.read_text(encoding="utf-8"))))
    }


class OncologyMathTests(unittest.TestCase):
    def test_reviewed_source_math_remains_explicit_and_separated(self):
        root = Path(__file__).resolve().parents[1]
        foundations = (root / "03_learning/bio_stats/BREAST_CANCER_STATISTICS_FOUNDATIONS.md").read_text()
        co05 = (root / "oncology/chapters/CO-05-essential-mathematics-i.md").read_text()
        co06 = (root / "oncology/chapters/CO-06-essential-mathematics-ii.md").read_text()
        co07 = (root / "oncology/chapters/CO-07-randomness-and-probability.md").read_text()

        self.assertIn(r"P(X\ge10)=1-P(X\le9)", foundations)
        self.assertNotIn("P(X>=10)", foundations)
        self.assertIn(r"p_A=\frac{18}{60}=0.30", co05)
        self.assertIn("This is a response proportion of 30%.", co05)
        self.assertNotIn(r"\%", co05)
        self.assertIn(r"p'(z)=p(z)\,\left(1-p(z)\right)", co06)
        self.assertNotIn(r"p(z)\{1-p(z)\}", co06)
        self.assertNotIn(r"\%", co07)

        displays = re.findall(r"(?<!\\)\$\$(.*?)(?<!\\)\$\$", co07, flags=re.DOTALL)
        ppv = [index for index, expression in enumerate(displays) if r"\mathrm{PPV}" in expression]
        npv = [index for index, expression in enumerate(displays) if r"\mathrm{NPV}" in expression]
        self.assertEqual(len(ppv), 1)
        self.assertEqual(len(npv), 1)
        self.assertNotEqual(ppv[0], npv[0], "PPV and NPV should remain separately rendered")

    def test_documentation_sources_have_no_ascii_control_characters(self):
        root = Path(__file__).resolve().parents[1]
        sources = _documentation_sources(root)
        self.assertTrue(sources, "documentation source inventory is empty")
        for path in sources:
            data = path.read_bytes()
            controls = [byte for byte in data if byte < 32 and byte not in (9, 10, 13)]
            self.assertEqual(controls, [], f"ASCII control character in {path.relative_to(root)}")

    def test_markdown_math_uses_github_delimiters_and_balanced_braces(self):
        root = Path(__file__).resolve().parents[1]
        tick = chr(96)
        for path in _documentation_sources(root):
            if path.suffix.lower() not in {".md", ".markdown", ".rmd", ".qmd"}:
                continue
            prose = _strip_inline_code(_strip_fenced_code(path.read_text(encoding="utf-8")))
            self.assertNotRegex(prose, r"\\operatorname",
                                f"GitHub rejects the \\operatorname macro in {path.relative_to(root)}")
            lines = prose.splitlines()
            visible = []
            fence = None
            for line in lines:
                stripped = line.lstrip()
                marker = tick if stripped.startswith(tick * 3) else "~" if stripped.startswith("~~~") else None
                if marker:
                    char = marker
                    width = len(stripped) - len(stripped.lstrip(char))
                    if fence is None:
                        fence = (char, width)
                    elif char == fence[0] and width >= fence[1]:
                        fence = None
                    continue
                if fence is None:
                    visible.append(line)
            body = "\n".join(visible)
            body = _strip_inline_code(body)
            rel = path.relative_to(root)
            for legacy in (r"\[", r"\]", r"\(", r"\)"):
                self.assertNotIn(legacy, body, f"non-GitHub math delimiter {legacy} in {rel}")
            markers = list(re.finditer(r"(?<!\\)\$\$", body))
            self.assertEqual(len(markers) % 2, 0, f"unpaired display-math delimiter in {rel}")
            display_ranges = []
            for opening, closing in zip(markers[::2], markers[1::2]):
                expression = body[opening.end():closing.start()]
                display_ranges.append((opening.start(), closing.end()))
                self._assert_balanced_math_braces(expression, rel)
            remaining = list(body)
            for start, end in reversed(display_ranges):
                for index in range(start, end):
                    if remaining[index] != "\n":
                        remaining[index] = " "
            for line_number, line in enumerate("".join(remaining).splitlines(), 1):
                inline = list(re.finditer(r"(?<!\\)\$(?!\$)", line))
                self.assertEqual(len(inline) % 2, 0,
                                 f"unpaired inline-math delimiter in {rel}:{line_number}")
                for opening, closing in zip(inline[::2], inline[1::2]):
                    self._assert_balanced_math_braces(
                        line[opening.end():closing.start()], f"{rel}:{line_number}"
                    )

    def test_math_render_evidence_covers_current_sources(self):
        root = Path(__file__).resolve().parents[1]
        evidence_path = root / "docs/math-render-acceptance.json"
        evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
        self.assertEqual(evidence.get("schema_version"), 1)
        expected_inventory = evidence["source_inventory"]
        sources = _documentation_sources(root)
        suffix_counts = {".md": 0, ".markdown": 0, ".rmd": 0, ".qmd": 0, ".tex": 0}
        for path in sources:
            suffix_counts[path.suffix.lower()] += 1
        self.assertEqual(len(sources), expected_inventory["file_count"])
        self.assertEqual(suffix_counts, expected_inventory["extensions"])

        documents = evidence.get("math_documents")
        self.assertIsInstance(documents, list)
        recorded = {item["path"]: item for item in documents}
        self.assertEqual(len(recorded), len(documents), "duplicate math evidence path")
        self.assertEqual(set(recorded), _prose_math_files(root))
        for relative, item in recorded.items():
            path = (root / relative).resolve()
            self.assertTrue(path.is_relative_to(root.resolve()), f"unsafe evidence path: {relative}")
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), item["source_sha256"],
                             f"stale render evidence for {relative}; rerender and reinspect it")
            for key in ("html_sha256", "pdf_sha256"):
                self.assertRegex(item[key], r"^[0-9a-f]{64}$", f"invalid {key} for {relative}")
            self.assertGreater(item["mathml_nodes"], 0)
            self.assertGreater(item["pdf_pages"], 0)
            self.assertEqual(item["pdf_visual_review"], "passed")
        self.assertEqual(sum(item["mathml_nodes"] for item in documents),
                         evidence["summary"]["mathml_nodes"])
        self.assertEqual(sum(item["pdf_pages"] for item in documents),
                         evidence["summary"]["pdf_pages_visually_reviewed"])

        gallery = evidence["graph_gallery_visual_review"]
        gallery_source = (root / gallery["path"]).resolve()
        self.assertTrue(gallery_source.is_relative_to(root.resolve()),
                        f"unsafe graph-gallery evidence path: {gallery['path']}")
        self.assertEqual(gallery["status"], "passed")
        self.assertEqual(hashlib.sha256(gallery_source.read_bytes()).hexdigest(),
                         gallery["source_sha256"],
                         "graph-gallery visual review is stale; rerender and reinspect it")
        for key in ("html_sha256", "pdf_sha256", "screenshot_sha256"):
            self.assertRegex(gallery[key], r"^[0-9a-f]{64}$",
                             f"invalid {key} for graph-gallery visual evidence")
        self.assertEqual(len(gallery["screenshot_dimensions"]), 2)
        self.assertTrue(all(isinstance(value, int) and value > 0
                            for value in gallery["screenshot_dimensions"]))
        self.assertTrue(gallery["visual_review"].strip())

    def _assert_balanced_math_braces(self, expression, location):
        depth = 0
        for char in expression:
            if char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                self.assertGreaterEqual(depth, 0, f"unbalanced math braces in {location}")
        self.assertEqual(depth, 0, f"unbalanced math braces in {location}")

    def test_exact_teaching_expectations(self):
        expected = {
            "population_incidence_per_100k": 30,
            "implied_incident_events": 24,
            "person_time_rate_per_1000_py": 20,
            "group_a_response_proportion": 0.3,
            "group_b_response_proportion": 0.2,
            "response_percentage_point_difference": 10,
            "response_ratio": 1.5,
            "lesion_length_mm": 25,
            "analyte_pg_ml": 800,
            "expression_log2_fold_change": 2,
            "abstract_doubled_quantity": 400,
            "standard_score": 1.5,
        }
        self.assertEqual(set(lab.fixture_summary()), set(expected))
        for key, value in expected.items():
            with self.subTest(key=key):
                self.assertAlmostEqual(lab.fixture_summary()[key], value, places=11)

    def test_reverse_algebra(self):
        observed = lab.incidence_per_100k(24, 80_000)
        self.assertAlmostEqual(lab.implied_events(observed, 80_000), 24)
        self.assertAlmostEqual(lab.incidence_per_100k(18, 40_000), 45)

    def test_proportion_semantics(self):
        self.assertEqual(lab.proportion(0, 5), 0.0)
        self.assertEqual(lab.proportion(5, 5), 1.0)
        # A population case count may exceed people if multiple primaries are counted.
        self.assertEqual(lab.incidence_per_100k(3, 2), 150_000.0)

    def test_logarithmic_reversal_and_extreme_finite_inputs(self):
        self.assertAlmostEqual(lab.log2_fold_change(80, 20), 2)
        self.assertAlmostEqual(lab.log2_fold_change(20, 80), -2)
        self.assertAlmostEqual(lab.log2_fold_change(48, 12), 2)
        self.assertAlmostEqual(
            lab.log2_fold_change(1e300, 1e-300),
            math.log2(1e300) - math.log2(1e-300)
        )

    def test_negative_cases(self):
        invalid = [
            (lab.proportion, (1, 0)),
            (lab.proportion, (3, 2)),
            (lab.proportion, (-1, 10)),
            (lab.proportion, (2.5, 10)),
            (lab.proportion, (True, 3)),
            (lab.incidence_per_100k, (-1, 100_000)),
            (lab.incidence_per_100k, (1, 0)),
            (lab.incidence_per_100k, (1, math.nan)),
            (lab.incidence_per_100k, (1, math.inf)),
            (lab.person_time_rate_per_1000, (2, 0)),
            (lab.person_time_rate_per_1000, (2, -4)),
            (lab.implied_events, (-1, 100)),
            (lab.absolute_proportion_difference, (-0.1, 0.5)),
            (lab.ratio_of_proportions, (0.2, 0)),
            (lab.ratio_of_proportions, (0.2, 1.2)),
            (lab.cm_to_mm, (-1,)),
            (lab.ng_ml_to_pg_ml, (-0.1,)),
            (lab.log2_fold_change, (0, 20)),
            (lab.log2_fold_change, (20, -5)),
            (lab.idealized_doubling, (100, 60, 0)),
            (lab.idealized_doubling, (100, -1, 30)),
            (lab.idealized_doubling, (100, 1e6, 0.01)),
            (lab.z_score, (50, 60, 0)),
        ]
        for function, args in invalid:
            with self.subTest(function=function.__name__, args=args):
                with self.assertRaises(ValueError):
                    function(*args)


if __name__ == "__main__":
    unittest.main()
