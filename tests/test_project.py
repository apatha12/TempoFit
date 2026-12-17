from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class AppMarkup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.resources = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "script" and attrs.get("src"):
            self.resources.append(attrs["src"])
        if tag == "link" and attrs.get("href"):
            self.resources.append(attrs["href"])

class TempoFitProjectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.js = (ROOT / "app.js").read_text(encoding="utf-8")
        cls.css = (ROOT / "styles.css").read_text(encoding="utf-8")
        cls.parser = AppMarkup()
        cls.parser.feed(cls.html)

    def test_local_page_resources_exist(self):
        for resource in self.parser.resources:
            self.assertFalse(resource.startswith("http"), resource)
            self.assertTrue((ROOT / resource).exists(), resource)

    def test_profile_covers_personalization_inputs(self):
        for field in ("goal", "level", "days", "equipment", "target", "duration"):
            self.assertIn(field, self.parser.ids)
            self.assertIn(field, self.js)

    def test_tracker_has_storage_export_and_delete_controls(self):
        for feature in ("localStorage", "exportData", "clearData", "finishWorkout", "logMovement"):
            self.assertIn(feature, self.js)
        self.assertIn("tempofit.v1", self.js)

    def test_accessibility_and_mobile_layout_hooks_exist(self):
        self.assertIn('aria-label="Main navigation"', self.html)
        self.assertIn('aria-live="polite"', self.html)
        self.assertIn("@media(max-width:760px)", self.css)

    def test_no_unconfigured_ai_or_remote_script(self):
        self.assertNotIn('<script src="http', self.html)
        self.assertNotIn("fetch(", self.js)
        self.assertIn("does not send this information to a server or use an AI model", self.js)

if __name__ == "__main__":
    unittest.main(verbosity=2)
