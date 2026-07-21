from __future__ import annotations

import json
import re
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROUTES = [
    ROOT / "index.html",
    ROOT / "emergency-electrician-kountze-tx" / "index.html",
    ROOT / "electrical-services" / "index.html",
    ROOT / "electrical-repair" / "index.html",
    ROOT / "panel-upgrades" / "index.html",
    ROOT / "generator-services" / "index.html",
    ROOT / "ev-charger-installation" / "index.html",
    ROOT / "about" / "index.html",
    ROOT / "reviews" / "index.html",
    ROOT / "service-area" / "index.html",
    ROOT / "contact" / "index.html",
    ROOT / "privacy" / "index.html",
]


class AuditParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.html_lang = ""
        self.h1_count = 0
        self.title_text = ""
        self.in_title = False
        self.meta: list[dict[str, str]] = []
        self.links: list[dict[str, str]] = []
        self.forms: list[dict[str, str]] = []
        self.controls: list[tuple[str, dict[str, str]]] = []
        self.label_fors: set[str] = set()
        self.json_ld: list[str] = []
        self._json_buffer: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value or "" for key, value in attrs}
        if tag == "html":
            self.html_lang = data.get("lang", "")
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            self.meta.append(data)
        elif tag == "link":
            self.links.append(data)
        elif tag == "form":
            self.forms.append(data)
        elif tag in {"input", "select", "textarea"} and data.get("type") != "hidden":
            self.controls.append((tag, data))
        elif tag == "label" and data.get("for"):
            self.label_fors.add(data["for"])
        elif tag == "script" and data.get("type") == "application/ld+json":
            self._json_buffer = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self._json_buffer is not None:
            self.json_ld.append("".join(self._json_buffer))
            self._json_buffer = None

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_text += data
        if self._json_buffer is not None:
            self._json_buffer.append(data)


def parse_page(path: Path) -> AuditParser:
    parser = AuditParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


class SiteStructureTests(unittest.TestCase):
    def test_expected_routes_exist(self) -> None:
        for page in ROUTES:
            with self.subTest(page=page):
                self.assertTrue(page.is_file())

    def test_semantics_and_metadata(self) -> None:
        titles: set[str] = set()
        descriptions: set[str] = set()
        canonicals: set[str] = set()
        for page in ROUTES:
            parser = parse_page(page)
            with self.subTest(page=page):
                self.assertEqual(parser.html_lang, "en-US")
                self.assertEqual(parser.h1_count, 1)
                title = parser.title_text.strip()
                self.assertTrue(20 <= len(title) <= 70, title)
                self.assertNotIn(title, titles)
                titles.add(title)
                description = next((m.get("content", "") for m in parser.meta if m.get("name") == "description"), "")
                self.assertTrue(70 <= len(description) <= 180, description)
                self.assertNotIn(description, descriptions)
                descriptions.add(description)
                robots = next((m.get("content", "") for m in parser.meta if m.get("name") == "robots"), "")
                self.assertEqual(robots, "noindex,nofollow")
                canonical = next((link.get("href", "") for link in parser.links if link.get("rel") == "canonical"), "")
                self.assertRegex(canonical, r"^https://yateselectricalservices\.com/")
                self.assertNotIn(canonical, canonicals)
                canonicals.add(canonical)

    def test_json_ld_is_valid_and_avoids_unverified_rating(self) -> None:
        for page in ROUTES:
            parser = parse_page(page)
            with self.subTest(page=page):
                self.assertGreaterEqual(len(parser.json_ld), 1)
                for raw in parser.json_ld:
                    payload = json.loads(raw)
                    serialized = json.dumps(payload)
                    self.assertNotIn("AggregateRating", serialized)
                    self.assertNotIn("openingHours", serialized)

    def test_every_form_control_has_a_visible_label(self) -> None:
        for page in ROUTES:
            parser = parse_page(page)
            with self.subTest(page=page):
                for tag, attrs in parser.controls:
                    control_id = attrs.get("id", "")
                    self.assertTrue(control_id, f"{tag} without id")
                    self.assertIn(control_id, parser.label_fors, f"{tag}#{control_id} without matching label")
                for form in parser.forms:
                    self.assertFalse(form.get("action"), "Prototype form must not have an external action")
                    self.assertIn("data-prototype-form", form)

    def test_confirmed_phone_is_used_consistently(self) -> None:
        for page in ROUTES:
            text = page.read_text(encoding="utf-8")
            with self.subTest(page=page):
                self.assertIn('href="tel:+14094349439"', text)
                self.assertIn("(409) 434-9439", text)

    def test_internal_absolute_routes_resolve(self) -> None:
        href_pattern = re.compile(r'href="(/[^"]*)"')
        ignored = {"/assets/site.css"}
        for page in ROUTES:
            for href in href_pattern.findall(page.read_text(encoding="utf-8")):
                clean = href.split("#", 1)[0].split("?", 1)[0]
                if not clean or clean in ignored:
                    continue
                target = ROOT / clean.lstrip("/")
                if clean.endswith("/"):
                    target = target / "index.html"
                with self.subTest(page=page, href=href):
                    self.assertTrue(target.exists(), f"Broken internal link {href}")

    def test_sitemap_and_prototype_robots(self) -> None:
        tree = ET.parse(ROOT / "sitemap.xml")
        namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locations = [node.text for node in tree.findall("s:url/s:loc", namespace)]
        self.assertEqual(len(locations), len(ROUTES))
        self.assertEqual(len(locations), len(set(locations)))
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Disallow: /", robots)

    def test_public_payload_stays_below_budget(self) -> None:
        shared = [ROOT / "assets" / "site.css", ROOT / "assets" / "site.js"]
        fonts = list((ROOT / "assets" / "fonts").glob("*.woff2"))
        total = (ROOT / "index.html").stat().st_size + sum(path.stat().st_size for path in shared + fonts)
        self.assertLess(total, 900 * 1024, f"Initial local asset set is {total} bytes")


if __name__ == "__main__":
    unittest.main()
