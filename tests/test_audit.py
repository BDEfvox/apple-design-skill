import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "apple-design", "scripts", "audit.py")
FIX = os.path.join(ROOT, "tests", "fixtures")


def run(*args):
    p = subprocess.run([sys.executable, SCRIPT] + list(args), capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def audit(*args):
    code, out, err = run(*(list(args) + ["--json"]))
    assert code == 0, err
    return json.loads(out)


def expected(path):
    """Set of (line, rule) from 'expect: RULE, RULE' markers in a fixture."""
    out = set()
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            m = re.search(r"expect:\s*([A-Z0-9, ]+)", line)
            if m:
                for rule in re.findall(r"[SW][WB]\d{3}", m.group(1)):
                    out.add((n, rule))
    return out


def found(path, *extra):
    return {(f["line"], f["rule"]) for f in audit(path, *extra)}


class FixtureTests(unittest.TestCase):
    def check_bad(self, name):
        path = os.path.join(FIX, name)
        self.assertEqual(found(path), expected(path))

    def test_bad_swift(self):
        self.check_bad("bad.swift")

    def test_bad_css(self):
        self.check_bad("bad.css")

    def test_bad_html(self):
        self.check_bad("bad.html")

    def test_bad_tsx(self):
        self.check_bad("bad.tsx")

    def test_every_rule_covered_by_fixtures(self):
        rules = set()
        for name in os.listdir(FIX):
            if name.startswith("bad"):
                rules |= {r for _, r in expected(os.path.join(FIX, name))}
        _, out, _ = run("--list-rules")
        all_rules = set(re.findall(r"^([SW][WB]\d{3})", out, re.M))
        self.assertEqual(len(all_rules), 34)
        self.assertEqual(all_rules - rules, set())

    def test_good_fixtures_are_clean(self):
        for name in ("good.swift", "good.css"):
            self.assertEqual(audit(os.path.join(FIX, name)), [], name)
        both = audit(os.path.join(FIX, "good.swift"), os.path.join(FIX, "good.css"), "--min-severity", "medium")
        self.assertEqual(both, [])


class CliTests(unittest.TestCase):
    def test_json_shape(self):
        data = audit(FIX)
        self.assertTrue(data)
        for f in data:
            self.assertEqual(set(f), {"file", "line", "rule", "severity", "message", "fix", "hig"})
            self.assertIsInstance(f["hig"], list)

    def test_min_severity(self):
        high = audit(FIX, "--min-severity", "high")
        self.assertTrue(high)
        self.assertEqual({f["severity"] for f in high}, {"high"})
        med = audit(FIX, "--min-severity", "medium")
        self.assertNotIn("low", {f["severity"] for f in med})

    def test_rules_filter(self):
        data = audit(FIX, "--rules", "SW001,WB003")
        self.assertEqual({f["rule"] for f in data}, {"SW001", "WB003"})

    def test_unknown_rule(self):
        code, _, err = run(FIX, "--rules", "XX999")
        self.assertEqual(code, 2)
        self.assertIn("XX999", err)

    def test_strict_exit_code(self):
        self.assertEqual(run(FIX)[0], 0)
        self.assertEqual(run(FIX, "--strict")[0], 1)
        self.assertEqual(run(os.path.join(FIX, "good.css"), "--strict")[0], 0)
        self.assertEqual(run(FIX, "--strict", "--rules", "SW003")[0], 0)  # low only

    def test_text_output(self):
        code, out, _ = run(os.path.join(FIX, "bad.swift"))
        self.assertEqual(code, 0)
        self.assertRegex(out, r"bad\.swift:\d+  \[HIGH\] SW002  ")
        self.assertIn("    fix: ", out)
        self.assertIn("    hig: typography", out)
        self.assertIn("By rule:", out)
        self.assertIn("Heuristic findings — open each location and confirm before reporting it.", out)

    def test_list_rules(self):
        code, out, _ = run("--list-rules")
        self.assertEqual(code, 0)
        self.assertIn("WB014", out)


class WalkTests(unittest.TestCase):
    def test_skips_dirs_minified_and_big_files(self):
        with tempfile.TemporaryDirectory() as d:
            css = "body { font-size: 9px; }\n"
            for sub in ("node_modules", "Pods", "src"):
                os.makedirs(os.path.join(d, sub))
                with open(os.path.join(d, sub, "a.css"), "w") as fh:
                    fh.write(css)
            with open(os.path.join(d, "src", "b.min.css"), "w") as fh:
                fh.write(css)
            with open(os.path.join(d, "src", "big.css"), "w") as fh:
                fh.write(css + "/* " + "x" * (1024 * 1024) + " */\n")
            files = {os.path.relpath(f["file"], d) for f in audit(d, "--rules", "WB001")}
            self.assertEqual(files, {os.path.join("src", "a.css")})

    def test_missing_path_and_odd_input(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "odd.css")
            with open(p, "wb") as fh:
                fh.write(b"}{ { ; @@ \xff\xfe a { color: } }}} {{{")
            code, out, err = run(p, os.path.join(d, "missing.css"))
            self.assertEqual(code, 0, err)
            self.assertIn("path not found", out)


class ContrastRuleTests(unittest.TestCase):
    def wb014(self, css):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "t.css")
            with open(p, "w") as fh:
                fh.write(css)
            return audit(p, "--rules", "WB014")

    def test_low_contrast_fires(self):
        self.assertEqual(len(self.wb014(".a { color: #999; background: #fff; }")), 1)

    def test_good_contrast_passes(self):
        self.assertEqual(self.wb014(".a { color: #1d1d1f; background: #fff; }"), [])

    def test_large_text_threshold(self):
        css = ".a { color: #888; background: #fff; %s }"
        self.assertEqual(len(self.wb014(css % "")), 1)  # 3.54:1 fails 4.5
        self.assertEqual(self.wb014(css % "font-size: 20px;"), [])  # passes 3:1
        self.assertEqual(self.wb014(css % "font-weight: 700;"), [])
        self.assertEqual(len(self.wb014(".a { color: #aaa; background: #fff; font-size: 20px; }")), 1)  # 2.3 < 3

    def test_rgb_colours(self):
        self.assertEqual(len(self.wb014(".a { color: rgb(200,200,200); background-color: rgb(255,255,255); }")), 1)


class CornerRuleTests(unittest.TestCase):
    def lines(self, name, text, rule):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, name)
            with open(p, "w") as fh:
                fh.write(text)
            return [f["line"] for f in audit(p, "--rules", rule)]

    def test_continuous_and_lookalikes_are_clean(self):
        swift = ("a.layer.cornerRadius = 12\na.layer.cornerCurve = .continuous\n"
                 "let s = RoundedRectangle(cornerRadius: 8)\n")
        for rule in ("SW017", "SW018", "SW019"):
            self.assertEqual(self.lines("t.swift", swift, rule), [], rule)

    def test_layer_radius_zero_and_comparison(self):
        swift = ("layer.cornerRadius = 0\nlayer.cornerRadius = 0.0\nif layer.cornerRadius == 8 {}\n"
                 "layer.cornerRadius = 0.5\n")
        self.assertEqual(self.lines("t.swift", swift, "SW019"), [4])

    def test_circular_forms(self):
        swift = "v.layer.cornerCurve = .circular\nlet s = RoundedCornerStyle.circular\n"
        self.assertEqual(self.lines("t.swift", swift, "SW018"), [1, 2])

    def test_radius_values_skipped(self):
        for val in ("8px", "201px", "999px", "50%", "1em", "var(--r)", "calc(12px + 2px)", "12px 12px",
                    "16px / 8px"):
            self.assertEqual(self.lines("t.css", ".a { border-radius: %s; }\n" % val, "WB015"), [], val)
        self.assertEqual(self.lines("t.css", "/* border-radius: 16px; */\n", "WB015"), [])

    def test_radius_bounds_and_forms(self):
        css = ".a { border-radius: 12px }\n.b { border-radius: 200px !important; }\n"
        self.assertEqual(self.lines("t.css", css, "WB015"), [1, 2])
        self.assertEqual(self.lines("t.tsx", "const a = { borderRadius: '20px' };\n", "WB015"), [1])
        self.assertEqual(self.lines("t.html", '<div style="border-radius:16px"></div>\n', "WB015"), [1])

    def test_corner_shape_suppresses(self):
        css = ".a { border-radius: 16px; }\n.b { corner-shape: superellipse(1.38); }\n"
        self.assertEqual(self.lines("t.css", css, "WB015"), [])
        js = "const a = { borderRadius: 16, cornerShape: 'squircle' };\n"
        self.assertEqual(self.lines("t.tsx", js, "WB015"), [])

    def test_radius_capped_at_three(self):
        css = ".a { border-radius: 16px; }\n" * 5
        self.assertEqual(self.lines("t.css", css, "WB015"), [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
