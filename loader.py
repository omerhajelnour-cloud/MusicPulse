"""Input, validation and file handling (Member 2)."""
from __future__ import annotations

import csv
import json
from pathlib import Path

from .models import Listen, ValidationError


def _build(rows: list[dict]) -> tuple[list[Listen], list[str]]:
    """Convert raw dict rows to Listen objects. Invalid rows are skipped and reported."""
    good: list[Listen] = []
    errors: list[str] = []
    for i, row in enumerate(rows, start=1):
        try:
            good.append(Listen.from_dict(row))
        except ValidationError as exc:
            errors.append(f"row {i}: {exc}")
    return good, errors


def load_json(path: str | Path) -> tuple[list[Listen], list[str]]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("JSON file must contain a list of records")
    return _build(data)


def load_csv(path: str | Path) -> tuple[list[Listen], list[str]]:
    with open(path, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return _build(rows)


def load_history(path: str | Path) -> tuple[list[Listen], list[str]]:
    """Load a .json or .csv file. Raises FileNotFoundError / ValueError on problems."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"data file not found: {p}")
    suffix = p.suffix.lower()
    if suffix == ".json":
        return load_json(p)
    if suffix == ".csv":
        return load_csv(p)
    raise ValueError(f"unsupported file type: {suffix} (use .json or .csv)")


def save_json(listens: list[Listen], path: str | Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump([x.to_dict() for x in listens], f, indent=2, ensure_ascii=False)


def save_csv(listens: list[Listen], path: str | Path) -> None:
    rows = [x.to_dict() for x in listens]
    if not rows:
        raise ValueError("nothing to save")
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
