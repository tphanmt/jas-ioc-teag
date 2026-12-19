"""Regression checks for capture-policy consistency and explicit no-op controls."""
import csv
import hashlib
import json
import shutil
from copy import deepcopy

import pytest

from e5_reference.assessment import eligible
from verify_exports import audit

SOURCE_IDS = [f"S{i:02d}" for i in range(1, 16)]
CONTROL_IDS = [
    f"{case}__{tag}"
    for case in ("H1_near", "H2_post")
    for tag in ("assertions_only", "no_semantic_transfer")
]


@pytest.mark.parametrize("source_id", SOURCE_IDS)
def test_strict_policy_has_no_source_identity_exceptions(source_id, data):
    source = next(s for s in data["sources"] if s["source_id"] == source_id)
    cutoff = {"case_id": source["case_id"], "cutoff": "2026-11-18T00:00:00Z"}
    assert eligible(source, cutoff, strict=True) != "eligible"
    # Changing an ID cannot supply missing historical-capture evidence.
    relabeled = deepcopy(source)
    relabeled["source_id"] = "S01" if source_id != "S01" else "renamed_regulator"
    assert eligible(source, cutoff, strict=True) == eligible(relabeled, cutoff, strict=True)


@pytest.mark.parametrize("prefix", ["H1_near", "H2_post"])
def test_strict_snapshots_are_not_executed_without_captures(prefix, rows):
    row = rows[prefix + "__strict_archive"]
    assert row["eligible_source_ids"] == []
    assert row["retained_proposition_ids"] == []
    assert row["execution_status"] == "not_executed_missing_snapshot"
    assert row["logical"]["survivor_ids"] is None
    assert row["metrics"]["PC"] is None
    assert row["metrics"]["reported_conclusion_count"] == 0
    # The primary dated-document policy remains a separate, unchanged policy.
    assert rows[prefix + "__integrated"]["execution_status"] == "executed"


@pytest.mark.parametrize("identifier", CONTROL_IDS)
def test_no_op_controls_are_explicit_and_scientifically_unchanged(identifier, rows, bundle):
    row = rows[identifier]
    baseline = rows[row["reference_id"]]
    assert row["assumption_note"].startswith("No-op control:")
    for key in (
        "eligible_source_ids", "retained_evidence_ids", "retained_proposition_ids",
        "qualification_ids", "authorized_constraint_ids", "event", "logical",
        "IOC", "numerical", "metrics",
    ):
        assert row[key] == baseline[key], key
    with (bundle / "assessment_summary.csv").open(newline="") as handle:
        summary = {r["configuration_id"]: r for r in csv.DictReader(handle)}
    assert summary[identifier]["comparison_role"] == "no_op_control"
    families = json.loads((bundle / "historical_sensitivity.json").read_text())
    family = next(f for f in families if identifier in f["model_ids"])
    assert identifier in family["no_op_control_ids"]
    assert identifier not in family["substantive_alternative_ids"]


def test_revised_counts_and_unchanged_primary_regulator_source(rows, bundle):
    ledger = json.loads((bundle / "status_ledger.json").read_text())
    assert ledger["executed_logical"] == 56
    assert ledger["executed_qualitative"] == 48
    assert ledger["not_executed"] == 14
    assert ledger["withheld_numerical"] == 70
    assert ledger["comparison_role_counts"] == {
        "baseline": 54, "substantive_alternative": 12, "no_op_control": 4,
    }
    assert rows["H1_planning__integrated"]["eligible_source_ids"] == ["S01"]


@pytest.mark.parametrize("mutation", [
    "regulator_exemption", "control_csv_role", "control_family_role",
    "old_execution_counts", "missing_no_op_note",
])
def test_rehashed_revision_corruptions_are_rejected(mutation, bundle, tmp_path):
    target = tmp_path / "corrupted"
    shutil.copytree(bundle, target)

    def load(name):
        return json.loads((target / name).read_text())

    def save(name, value):
        (target / name).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")

    if mutation in ("regulator_exemption", "missing_no_op_note"):
        records = load("configurations.json")
        if mutation == "regulator_exemption":
            row = next(r for r in records if r["configuration_id"] == "H1_near__strict_archive")
            row["eligible_source_ids"] = ["S01"]
            next(a for a in row["availability_ledger"] if a["source_id"] == "S01")["status"] = "eligible"
        else:
            next(r for r in records if r["configuration_id"] == CONTROL_IDS[0])["assumption_note"] = "Distinct interpretation alternative"
        save("configurations.json", records)
    elif mutation == "control_csv_role":
        path = target / "assessment_summary.csv"
        path.write_text(path.read_text().replace("no_op_control", "substantive_alternative"))
    elif mutation == "control_family_role":
        families = load("historical_sensitivity.json")
        families[0]["no_op_control_ids"] = []
        save("historical_sensitivity.json", families)
    else:
        ledger = load("status_ledger.json")
        ledger.update(executed_logical=57, executed_qualitative=49, not_executed=13)
        save("status_ledger.json", ledger)

    manifest = load("manifest.json")
    for name in manifest["artifact_sha256"]:
        manifest["artifact_sha256"][name] = hashlib.sha256((target / name).read_bytes()).hexdigest()
    save("manifest.json", manifest)
    with pytest.raises((AssertionError, KeyError, ValueError, FileNotFoundError, TypeError)):
        audit(target)
