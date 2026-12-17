#!/usr/bin/env python3
"""Independently audit G4 external outputs using only Python's standard library."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROTOCOL = ROOT / "04_machine_learning/survival-protocol.md"
CONTRACT = ROOT / "04_machine_learning/evidence/survival-contract-v1.json"
RUNNER = ROOT / "04_machine_learning/validation/run_g4_survival.R"
HORIZON = 24.0


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def km_survival(rows: list[dict], time_key: str, event_key: str, horizon: float, *, left: bool = False) -> float:
    """Kaplan-Meier product limit; ties use all at-risk rows at that time."""
    event_times = sorted({
        float(row[time_key]) for row in rows
        if int(row[event_key]) == 1 and (float(row[time_key]) < horizon if left else float(row[time_key]) <= horizon)
    })
    survival = 1.0
    for time in event_times:
        at_risk = sum(float(row[time_key]) >= time for row in rows)
        events = sum(float(row[time_key]) == time and int(row[event_key]) == 1 for row in rows)
        if at_risk <= 0 or events > at_risk:
            raise ValueError("invalid Kaplan-Meier risk set")
        survival *= 1.0 - events / at_risk
    return survival


def close(actual: float, expected: float, label: str, tolerance: float = 2e-12) -> None:
    if not math.isfinite(actual) or not math.isclose(actual, expected, rel_tol=tolerance, abs_tol=tolerance):
        raise ValueError(f"independent numerical mismatch: {label}")


def audit(run_dir: Path) -> dict:
    run_dir = run_dir.resolve(strict=True)
    if run_dir == ROOT or ROOT in run_dir.parents:
        raise ValueError("G4 row-level output must remain outside the public repository")
    required = ["frozen-sources.json", "run-status.json", "synthetic-input.csv", "person-allocation.json",
                "out-of-fold-predictions.csv", "assessment-summary.json"]
    if any(not (run_dir / name).is_file() for name in required):
        raise ValueError("external G4 run is incomplete")
    freeze = json.loads((run_dir / "frozen-sources.json").read_text())
    status = json.loads((run_dir / "run-status.json").read_text())
    allocation = json.loads((run_dir / "person-allocation.json").read_text())
    summary = json.loads((run_dir / "assessment-summary.json").read_text())
    if status.get("status") != "complete" or freeze.get("protocol_commit") != "d53de90837342d661e5528e8d7c15995e5bccd01":
        raise ValueError("G4 completion status or frozen protocol revision mismatch")
    for field, path in (("protocol_sha256", PROTOCOL), ("contract_sha256", CONTRACT), ("implementation_sha256", RUNNER)):
        if freeze.get(field) != sha256(path):
            raise ValueError(f"frozen source hash mismatch: {field}")
    if summary.get("protocol_id") != "oncology-synthetic-survival-g4-v1":
        raise ValueError("G4 protocol identity mismatch")

    with (run_dir / "synthetic-input.csv").open(newline="") as stream:
        reader = csv.DictReader(stream)
        expected_fields = ["person_id", "age_years", "marker", "time_months", "event"]
        if reader.fieldnames != expected_fields:
            raise ValueError("G4 input schema mismatch")
        data = list(reader)
    expected_ids = {f"S{i:03d}" for i in range(1, 241)}
    data_by_id = {row["person_id"]: row for row in data}
    if len(data) != 240 or set(data_by_id) != expected_ids:
        raise ValueError("G4 synthetic cohort identity/count mismatch")
    for row in data:
        age, marker, time, event = (float(row[key]) for key in ("age_years", "marker", "time_months", "event"))
        if not all(map(math.isfinite, (age, marker, time, event))) or not 30 <= age <= 75 or not 0 < time <= 60 or event not in (0, 1):
            raise ValueError("G4 synthetic field validation failed")
    if sha256(run_dir / "synthetic-input.csv") != status.get("input_sha256"):
        raise ValueError("G4 synthetic input digest mismatch")

    reserved = allocation.get("reserved_people", [])
    development = allocation.get("development_people", [])
    folds = allocation.get("outer_test_folds", {})
    if len(reserved) != 60 or len(development) != 180 or len(folds) != 3 or any(len(v) != 60 for v in folds.values()):
        raise ValueError("G4 partition size mismatch")
    flat_folds = [person for group in folds.values() for person in group]
    if len(set(reserved + development)) != 240 or set(reserved + development) != expected_ids or len(set(flat_folds)) != 180 or set(flat_folds) != set(development):
        raise ValueError("G4 partition overlap or coverage failure")

    with (run_dir / "out-of-fold-predictions.csv").open(newline="") as stream:
        predictions = list(csv.DictReader(stream))
    oof_ids = [row["person_id"] for row in predictions]
    if len(predictions) != 180 or len(set(oof_ids)) != 180 or set(oof_ids) != set(development):
        raise ValueError("G4 out-of-fold identity/count mismatch")
    prediction_by_id = {row["person_id"]: row for row in predictions}
    fold_reports = summary.get("folds", {})
    if set(fold_reports) != set(folds):
        raise ValueError("G4 fold report mismatch")

    cox_contributions, null_contributions = [], []
    for fold, test_ids in folds.items():
        train_ids = set(development) - set(test_ids)
        train = [data_by_id[person] for person in train_ids]
        test = [data_by_id[person] for person in test_ids]
        test_predictions = [prediction_by_id[person] for person in test_ids]
        report = fold_reports[fold]
        events_train = sum(int(row["event"]) for row in train)
        events_test = sum(int(row["event"]) for row in test)
        events_test_24 = sum(int(row["event"]) == 1 and float(row["time_months"]) <= HORIZON for row in test)
        if events_train < 15 or events_test < 5 or events_test_24 < 3:
            raise ValueError("G4 fixed event feasibility gate failed")
        reverse_train = [{**row, "reverse_event": str(1 - int(row["event"]))} for row in train]
        g24 = km_survival(reverse_train, "time_months", "reverse_event", HORIZON)
        if g24 < 0.20 or max(float(row["time_months"]) for row in train) < HORIZON:
            raise ValueError("G4 censoring support gate failed")
        close(float(report["censor_survival_24"]), g24, f"{fold} Ghat(24)")
        null24 = km_survival(train, "time_months", "event", HORIZON)
        fold_cox, fold_null = [], []
        for source, predicted in zip(test, test_predictions):
            time, event = float(source["time_months"]), int(source["event"])
            cox_probability = float(predicted["cox_survival_24"])
            null_probability = float(predicted["null_survival_24"])
            if not 0 <= cox_probability <= 1 or not 0 <= null_probability <= 1:
                raise ValueError("G4 invalid survival probability")
            close(null_probability, null24, f"{fold} training-only null probability")
            if event == 1 and time <= HORIZON:
                weight = km_survival(reverse_train, "time_months", "reverse_event", time, left=True)
                if weight <= 0:
                    raise ValueError("G4 nonpositive Ghat(t-) support")
                cox_value, null_value = cox_probability**2 / weight, null_probability**2 / weight
            elif time > HORIZON:
                cox_value, null_value = (1 - cox_probability)**2 / g24, (1 - null_probability)**2 / g24
            else:
                cox_value = null_value = 0.0
            close(float(predicted["cox_brier_contribution"]), cox_value, f"{fold} Cox person contribution")
            close(float(predicted["null_brier_contribution"]), null_value, f"{fold} null person contribution")
            fold_cox.append(cox_value)
            fold_null.append(null_value)
        cox_contributions.extend(fold_cox)
        null_contributions.extend(fold_null)
        close(float(report["cox_brier"]), sum(fold_cox) / 60, f"{fold} Cox Brier")
        close(float(report["null_brier"]), sum(fold_null) / 60, f"{fold} null Brier")

    cox_brier, null_brier = sum(cox_contributions) / 180, sum(null_contributions) / 180
    close(float(summary["pooled_oof_cox_ipcw_brier_24"]), cox_brier, "pooled Cox Brier")
    close(float(summary["pooled_oof_null_ipcw_brier_24"]), null_brier, "pooled null Brier")
    close(float(summary["cox_minus_null"]), cox_brier - null_brier, "pooled contrast")
    expected_bins = ("[0,.33)", "[.33,.66)", "[.66,1]")
    reported_bins = {item["bin"]: item for item in summary.get("calibration", [])}
    if set(reported_bins) != set(expected_bins):
        raise ValueError("G4 fixed calibration bins mismatch")
    for label in expected_bins:
        if label == "[0,.33)":
            members = [row for row in predictions if float(row["cox_survival_24"]) < .33]
        elif label == "[.33,.66)":
            members = [row for row in predictions if .33 <= float(row["cox_survival_24"]) < .66]
        else:
            members = [row for row in predictions if .66 <= float(row["cox_survival_24"]) <= 1]
        observed_rows = [data_by_id[row["person_id"]] for row in members]
        events = sum(int(row["event"]) for row in observed_rows)
        report = reported_bins[label]
        close(float(report["people"]), float(len(members)), f"{label} calibration denominator")
        close(float(report["events"]), float(events), f"{label} calibration event count")
        followup_supported = bool(observed_rows) and max(float(row["time_months"]) for row in observed_rows) >= HORIZON
        available = len(members) >= 15 and events >= 5 and followup_supported
        if not available:
            if report.get("status") != "unavailable":
                raise ValueError("G4 unsupported calibration bin must remain unavailable")
            continue
        if report.get("status") != "descriptive":
            raise ValueError("G4 supported calibration bin status mismatch")
        predicted_mean = sum(float(row["cox_survival_24"]) for row in members) / len(members)
        observed_km = km_survival(observed_rows, "time_months", "event", HORIZON)
        close(float(report["predicted_mean"]), predicted_mean, f"{label} predicted mean")
        close(float(report["observed_km_24"]), observed_km, f"{label} observed KM")
    return {"people": 240, "development_people": 180, "reserved_people": 60,
            "pooled_cox_brier_24": cox_brier, "pooled_null_brier_24": null_brier,
            "cox_minus_null": cox_brier - null_brier,
            "max_abs_person_contribution_difference": max(
                abs(float(row["cox_brier_contribution"]) - expected)
                for row, expected in zip(predictions, cox_contributions)
            )}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_directory", type=Path)
    args = parser.parse_args()
    result = audit(args.run_directory)
    print("PASS: independently verified G4 frozen inputs, splits, training-only censor KM, null probabilities and IPCW Brier")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
