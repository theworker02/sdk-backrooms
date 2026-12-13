import json
import subprocess
import sys
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

from lab.car import drive
from lab.github_v2 import project
from lab.phone import preview
from lab.rms import RecordStore
from shelves import ROOT, read_catalog, render


class Tests(unittest.TestCase):
    def test_index_matches_sources(self):
        items = read_catalog()
        self.assertEqual(render(items), (ROOT / "CATALOG.md").read_text(encoding="utf8"))
        self.assertEqual(len(items), 100)
        self.assertEqual(sum(i["level"] == "Built" for i in items), 4)

    def test_search_and_empty(self):
        def search(term):
            return subprocess.check_output([sys.executable, str(ROOT / "shelves.py"), term])
        self.assertIn(b"Fossil Wrist", search("fOsSiL"))
        self.assertIn(b"No matching", search("no_such_kit"))

    def test_car(self):
        self.assertEqual(drive("#31"), "S . . >")
        self.assertEqual(drive("24"), "S <")
        self.assertEqual(drive("014"), ".\n.\n^")
        for keys in ("", "5", "1"*81):
            with self.assertRaises(ValueError):
                drive(keys)

    def test_menu(self):
        menu = (ROOT / "lab/menu.xml").read_bytes()
        self.assertIn("> Lost and found", preview(menu, 2))
        self.assertNotIn("lost.xml", preview(menu))
        with self.assertRaises(ValueError):
            preview(menu, 4)
        for bad in (b"", b"z"*16385, b"<menu/>", b"<!DOCTYPE x>"+menu,
                    menu.replace(b"music.xml", b""), b"\xff", b"<"):
            with self.assertRaises(ValueError):
                preview(bad)

    def test_persistence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "store"
            with closing(RecordStore(path)) as store:
                self.assertEqual(store.addRecord(b""), 1)
                store.setRecord(1, b"\x00\xff")
                store.deleteRecord(store.addRecord(b"remove"))
            with closing(RecordStore(path)) as store:
                self.assertEqual(store.getRecord(1), b"\x00\xff")
                self.assertEqual(store.addRecord(b"next"), 3)
                with self.assertRaises(KeyError):
                    store.getRecord(2)
                with self.assertRaises(KeyError):
                    store.setRecord(2, b"bad")
                with self.assertRaises(ValueError):
                    store.deleteRecord(0)
                with self.assertRaises(TypeError):
                    store.addRecord("text")

    def test_projection(self):
        data = json.loads((ROOT / "lab/repository.json").read_text())
        projected = project(data)["repository"]
        self.assertEqual(projected["owner"], "example")
        self.assertEqual(projected["forks"], 7)
        self.assertEqual(projected["url"], data["html_url"])
        for change in ({"private": True}, {"owner": {}}, {"forks_count": True}, {"name": ""}):
            with self.assertRaises(ValueError):
                project(data | change)

    def test_missing_menu(self):
        result = subprocess.run([sys.executable, "lab/phone.py", "absent.xml"],
                                cwd=ROOT, capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"absent.xml", result.stderr)
