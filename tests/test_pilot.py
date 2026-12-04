"""Exercise the participant commands against an isolated checkout."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class PilotTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        shutil.copy(Path(__file__).resolve().parents[1] / "pilot.py", self.root)
        self.write("records/problems/build.json", {
            "kind": "problem", "id": "build", "title": "Build", "summary": "Pilot store",
            "curiosity_hook": "Can a second person pick this up?",
        })
        self.write("records/opportunities/try.json", {
            "kind": "opportunity", "id": "try", "problem_id": "build", "title": "Try a handoff",
            "why_it_matters": "Someone can build on it.", "next_step": "Read one observation.",
            "expected_output": "One response", "assessment": "Trace the evidence.", "materials": [],
        })

    def write(self, name, value):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value), encoding="utf-8")

    def read(self, name):
        return json.loads((self.root / name).read_text(encoding="utf-8"))

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, "pilot.py", *args], cwd=self.root,
                                capture_output=True, text=True)
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
        return result.stdout if ok else result.stderr

    def draft(self, *options):
        self.cli("draft", "--opportunity", "try", "--author", "Test participant",
                 "--title", "An observation", "--out", "draft.json", *options)
        item = self.read("draft.json")
        item.update(ai_assistance="Drafted with test software.", summary="The next step was unclear.",
                    method="Read the referenced brief.", evidence=["The brief requires a checkout."],
                    limitations="Synthetic fixture for the CLI test.")
        self.write("draft.json", item)
        return item

    def review(self, filename="review.json"):
        self.cli("review-template", "draft.json", "--out", filename)
        review = self.read(filename)
        review.update(reviewer="Test reviewer", model="Test fixture", model_version="not exposed",
                      checks="Compared against the brief.", findings="Critical: more evidence is needed.",
                      limitations="No real participant was observed.")
        self.write(filename, review)
        return review

    def test_versioned_round_trip(self):
        item = self.draft()
        name = item["id"]
        ref = name + "@1"
        self.review()
        self.cli("submit", "draft.json", "review.json")
        self.cli("submit", "draft.json", "review.json", ok=False)
        self.cli("human-review", ref, "--reviewer", "Test reader", "--findings", "Alternative explanation",
                 "--basis", "Reviewed the brief.", "--limitations", "One case.")
        self.cli("revise", name, "--out", "new.json")
        new = self.read("new.json")
        self.assertEqual(new["revision"], 2)
        new["summary"] = "Revision two incorporates the reader's alternative."
        self.write("draft.json", new)
        self.review("review2.json")
        self.cli("submit", "draft.json", "review2.json")
        (self.root / "draft.json").unlink()
        response = self.draft("--responds-to", ref)
        self.review("response-review.json")
        self.cli("submit", "draft.json", "response-review.json")

        old = json.loads(self.cli("show", ref))
        self.assertEqual(old["versions"][0]["contribution"], item)
        self.assertEqual(old["human_reviews"][0]["reviewer"], "Test reader")
        self.assertEqual(old["linked_responses"][0]["id"], response["id"])
        latest = json.loads(self.cli("show", name + "@2"))
        self.assertEqual(latest["human_reviews"], [])
        self.assertEqual(latest["linked_responses"], [])
        self.assertIn(name + "@2", self.cli("start"))
        self.assertIn("3 reviewed contribution version(s)", self.cli("check"))

    def test_rejects_stale_review_wrong_targets_and_incomplete_review(self):
        item = self.draft()
        review = self.review()
        for key, value in (("target_id", "other"), ("target_revision", 2),
                           ("model_version", ""), ("findings", "TODO"), ("kind", "human_review")):
            with self.subTest(key=key):
                self.write("bad.json", dict(review, **{key: value}))
                self.cli("submit", "draft.json", "bad.json", ok=False)
        item["title"] += " changed"
        self.write("draft.json", item)
        self.assertIn("changed", self.cli("submit", "draft.json", "review.json", ok=False))
        self.assertEqual(list(self.root.glob("records/contributions/*.json")), [])

    def test_rejects_missing_link_and_forbids_drafts_in_records(self):
        self.cli("draft", "--opportunity", "try", "--author", "Reader", "--title", "Idea",
                 "--out", "records/bad.json", ok=False)
        item = self.draft()
        item["related"] = [{"id": "missing", "revision": 1, "relation": "challenges"}]
        self.write("draft.json", item)
        self.review()
        self.assertIn("Unknown contribution", self.cli("submit", "draft.json", "review.json", ok=False))

    def test_base_rejects_edits_and_deletion(self):
        self.draft()
        self.review()
        path = self.root / self.cli("submit", "draft.json", "review.json").strip()
        for args in (["init", "-q"], ["add", "records"],
                     ["-c", "user.name=Pilot test", "-c", "user.email=test@example.invalid",
                      "-c", "commit.gpgsign=false", "commit", "-qm", "Record test fixture"]):
            subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)
        self.cli("check", "--base", "HEAD")
        value = self.read(path)
        value["ai_review"]["findings"] = "Silently replaced."
        self.write(path, value)
        self.assertIn("preserved", self.cli("check", "--base", "HEAD", ok=False))
        path.unlink()
        self.assertIn("preserved", self.cli("check", "--base", "HEAD", ok=False))
