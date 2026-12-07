#!/usr/bin/env python3
"""Deterministic verification of the de-identified qualitative matrices (S2, S4, S5).

Uses only the Python standard library. Confirms exact schema columns, record counts,
participant cross-references, and summary breakdowns reported in the manuscript.
"""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent

S2_COLUMNS = (
    "Participant_ID",
    "Degree_Stage",
    "Discipline",
    "Time_in_UK",
    "First_Hand_Episodes_Count",
    "Cautionary_Accounts_Count",
    "Primary_Sources_Discussed",
)

S4_COLUMNS = (
    "Episode_ID",
    "Participant_ID",
    "Task_Domain",
    "Concrete_Task",
    "Initial_Source",
    "Prompting_Uncertainty_or_Barrier",
    "Consultation_Pathway",
    "Interpersonal_Involvement",
    "Social_Cost_of_Asking",
    "Interim_Outcome",
)

S5_COLUMNS = (
    "Account_ID",
    "Narrator_Participant_ID",
    "Task_Domain",
    "Reported_Third_Party_Task",
    "Initial_Source_Reported",
    "Unresolved_Gap_or_Omitted_Check",
    "Reported_Pathway",
    "Peer_Intervention",
    "Reported_Barrier_to_Asking",
    "Reported_Consequence",
)


def read_strict_csv(path: Path, expected_columns: tuple[str, ...]) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or tuple(reader.fieldnames) != expected_columns:
            raise AssertionError(
                f"{path.name}: expected columns {expected_columns}, got {reader.fieldnames}"
            )
        rows = []
        for idx, row in enumerate(reader, start=2):
            if None in row or any(v is None or not v.strip() for v in row.values()):
                raise AssertionError(f"{path.name}:{idx}: empty or malformed cell")
            rows.append({k: v.strip() for k, v in row.items()})
    return rows


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    s2_path = ROOT / "S2_Participant_Characteristics.csv"
    s4_path = ROOT / "S4_First_Hand_Episodes_Matrix.csv"
    s5_path = ROOT / "S5_Cautionary_Accounts_Matrix.csv"

    participants = read_strict_csv(s2_path, S2_COLUMNS)
    episodes = read_strict_csv(s4_path, S4_COLUMNS)
    cautionary = read_strict_csv(s5_path, S5_COLUMNS)

    expected_pids = [f"P{i:02d}" for i in range(1, 16)]
    actual_pids = [r["Participant_ID"] for r in participants]
    assert actual_pids == expected_pids, f"Expected P01..P15, got {actual_pids}"
    assert len(episodes) == 55, f"Expected 55 first-hand episodes, got {len(episodes)}"
    assert len(cautionary) == 13, f"Expected 13 cautionary accounts, got {len(cautionary)}"

    masters = sum(1 for r in participants if "Master's" in r["Degree_Stage"])
    undergrads = sum(1 for r in participants if "Undergraduate" in r["Degree_Stage"])
    assert masters == 11 and undergrads == 4, (
        f"Expected 11 Master's and 4 Undergraduates, got {masters} and {undergrads}"
    )

    ep_ids = [r["Episode_ID"] for r in episodes]
    assert len(ep_ids) == len(set(ep_ids)), "Duplicate Episode_ID detected"
    acc_ids = [r["Account_ID"] for r in cautionary]
    assert len(acc_ids) == len(set(acc_ids)), "Duplicate Account_ID detected"

    for p in participants:
        pid = p["Participant_ID"]
        ep_count = sum(1 for e in episodes if e["Participant_ID"] == pid)
        ca_count = sum(1 for c in cautionary if c["Narrator_Participant_ID"] == pid)
        assert ep_count == int(p["First_Hand_Episodes_Count"]), (
            f"{pid}: S2 First_Hand_Episodes_Count={p['First_Hand_Episodes_Count']} != S4 count={ep_count}"
        )
        assert ca_count == int(p["Cautionary_Accounts_Count"]), (
            f"{pid}: S2 Cautionary_Accounts_Count={p['Cautionary_Accounts_Count']} != S5 count={ca_count}"
        )

    narrators_with_cautionary = {c["Narrator_Participant_ID"] for c in cautionary}
    assert len(narrators_with_cautionary) == 12, (
        f"Expected 12 participants reporting 13 cautionary stories, got {len(narrators_with_cautionary)}"
    )

    print("PASS: All manuscript counts and cross-table invariants verified.")
    print(f"  Participants: {len(participants)} (11 one-year Master's, 4 Undergraduates)")
    print(f"  First-hand information episodes: {len(episodes)}")
    print(f"  Third-party cautionary accounts: {len(cautionary)} (across {len(narrators_with_cautionary)} narrators)")
    for p in (
        ROOT / "S1_Interview_Guide.md",
        s2_path,
        ROOT / "S3_Coding_Framework.md",
        s4_path,
        s5_path,
    ):
        print(f"  SHA-256 ({p.name}): {sha256_of(p)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
