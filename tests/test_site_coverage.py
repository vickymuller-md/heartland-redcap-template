"""Check the synthetic discussion sheet without loading it into REDCap."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    with (ROOT / path).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


class CoverageExercise(unittest.TestCase):
    def test_observer_sheet_preserves_scope_and_missingness(self):
        sample = rows("examples/site-coverage-example.csv")
        self.assertEqual([r["domain"] for r in sample], [
            "Risk assessment", "Medication review and access", "Monitoring",
            "Discharge education", "Follow-up", "Staffing", "Community support",
            "Financial access",
        ])
        self.assertEqual([r["coverage_state"] for r in sample], list("LPLLUGUL"))
        for row in sample:
            self.assertEqual((row["exercise_id"], row["site_code"], row["shift"],
                              row["reviewer_role"], row["toolkit"]),
                             ("SYN-01", "SIM-A", "08:00-16:00 UTC", "Observer A", "v3.5.0-rc.1"))
            for column in row:
                self.assertRegex(column, "^[a-z_]{1,26}$")
                if column != "accepted_at":
                    self.assertTrue(row[column].strip())
            self.assertEqual(row["accepted_at"], "09:40" if row["coverage_state"] == "P" else "")
        self.assertEqual(sample[1]["scope"], "Advise on one access issue")
        self.assertEqual(sample[5]["backup_role"], "Unavailable")

    def test_worksheet_is_separate_from_the_held_instrument(self):
        dictionary = rows("instruments/heartland_data_dictionary.csv")
        self.assertEqual(len(dictionary), 75)
        self.assertEqual(len({r["Form Name"] for r in dictionary}), 5)
        names = {r["Variable / Field Name"] for r in dictionary}
        self.assertTrue(names.isdisjoint(rows("examples/site-coverage-example.csv")[0]))
        for key in ("facility_tier", "bl_risk_tier", "mo_track", "bl_enrichd_score",
                    "gdmt_arni_acei_arb_target", "gdmt_init_tier", "out_gdmt_optimized"):
            self.assertIn(key, names)
            self.assertIn(key, (ROOT / "docs/site_coverage.md").read_text())

    def test_companion_examples_when_checked_out_together(self):
        site = ROOT.parent / "heartland-redcap-site/public/site-coverage-example.csv"
        example = ROOT.parent / "fhir-ig/site/public/site-coverage-example.json"
        if not site.exists() or not example.exists():
            self.skipTest("Companion site checkouts are optional")
        self.assertEqual(site.read_bytes(), (ROOT / "examples/site-coverage-example.csv").read_bytes())
        data = json.loads(example.read_text())
        context = {k: data[k] for k in
                   ("toolkit", "exercise_id", "site_code", "shift", "reviewer_role")}
        expected = []
        for task in data["functions"]:
            fields = {k: v for k, v in task.items() if k != "questionnaire_item"}
            expected.append({**context, **fields})
        self.assertEqual(expected, rows("examples/site-coverage-example.csv"))
