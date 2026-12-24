"""Negative controls for the read-only evidence check. No network in unit tests."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_live_evidence import check


class LiveEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.record = dict(repository="C51-Board-Lab", main_sha="a" * 40,
                           source="src", tests="test", documentation=None,
                           pr="https://github.com/REliasCheng/C51-Board-Lab/pull/6",
                           main_ci="https://github.com/REliasCheng/C51-Board-Lab/actions/runs/123")
        sha = self.record["main_sha"]
        self.responses = {
            "commits/main": dict(sha=sha),
            f"git/trees/{sha}?recursive=1": dict(truncated=False, tree=[
                dict(type="blob", path="src"), dict(type="blob", path="test")]),
            "pulls/6": dict(merged=True, base=dict(ref="main"), merge_commit_sha=sha),
            "actions/runs/123": dict(head_branch="main", head_sha=sha, status="completed",
                                     conclusion="success", event="push"),
            "actions/runs/123/jobs?per_page=100": dict(total_count=1, jobs=[dict(conclusion="success")]),
        }

    def read(self, path):
        return self.responses[path.split("/", 1)[1]]

    def test_success_and_missing_doc_link(self):
        self.assertEqual(check(self.record, set(), self.read), "1 successful jobs")
        with self.assertRaisesRegex(ValueError, "missing paths"):
            check(self.record, {"missing.c"}, self.read)

    def test_reject_drift_wrong_merge_or_wrong_run(self):
        for key, change in [
            ("commits/main", dict(sha="b" * 40)),
            ("pulls/6", dict(merged=False)),
            ("actions/runs/123", dict(head_sha="c" * 40)),
            ("actions/runs/123", dict(event="pull_request")),
            ("actions/runs/123/jobs?per_page=100", dict(total_count=2)),
            ("actions/runs/123/jobs?per_page=100", dict(jobs=[dict(conclusion="skipped")])),
        ]:
            with self.subTest(change=change):
                original = self.responses[key]
                self.responses[key] = {**original, **change}
                with self.assertRaises(ValueError):
                    check(self.record, set(), self.read)
                self.responses[key] = original
