import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from animal_rights.core import analyze, chart_svg, demo_items
from animal_rights.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestAra1570(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_items())
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["readiness_pct"], 42)
        self.assertEqual(s["urgent_count"], 3)
        self.assertEqual(s["avg_level"], 3.5)
        self.assertTrue(s["next_steps"])
    def test_order_and_gaps(self):
        s = analyze(demo_items())
        levels = [i["level"] for i in s["items"]]
        self.assertEqual(levels, sorted(levels, reverse=True))
        for name in s["evidence_gaps"]:
            item = next(i for i in s["items"] if i["name"] == name)
            self.assertEqual(item["evidence"], 0)
    def test_errors(self):
        with self.assertRaises(ValueError): analyze([])
        bad = [dict(demo_items()[0], kind="unknown_kind")]
        with self.assertRaises(ValueError): analyze(bad)
        bad2 = [dict(demo_items()[0], level=9)]
        with self.assertRaises(ValueError): analyze(bad2)
        bad3 = [dict(demo_items()[0], status="nope")]
        with self.assertRaises(ValueError): analyze(bad3)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_items()), chart_svg(demo_items()))
        self.assertIn("ARA 1570", chart_svg(demo_items()))
    def test_trilingual_page(self):
        for needle in ['"en":', '"pt":', '"es":', "localStorage", "ara1570-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "hero", "indicators", "nextsteps", "run", "limits"]:
            self.assertEqual(len(re.findall(r'"' + key + r'":', PAGE)), 3, key)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/reports.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh)["items"])["count"], 6)

if __name__ == "__main__":
    unittest.main()
