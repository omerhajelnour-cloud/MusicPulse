"""Data model for MusicPulse (Member 1: data model and Python foundations)."""
from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any

REQUIRED_FIELDS: tuple[str, ...] = ("played_at", "track", "artist", "genre", "duration_sec")


class ValidationError(ValueError):
    """Raised when a listening record is missing fields or has bad values."""


@dataclass(frozen=True)
class Listen:
    """One listening event. frozen=True makes it immutable (like a tuple)."""

    played_at: datetime
    track: str
    artist: str
    genre: str
    duration_sec: int

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Listen":
        """Build a Listen from a dict, validating required fields and types."""
        missing = [f for f in REQUIRED_FIELDS if f not in data or str(data[f]).strip() == ""]
        if missing:
            raise ValidationError(f"missing fields: {', '.join(missing)}")
        try:
            played_at = datetime.fromisoformat(str(data["played_at"]).strip())
        except ValueError as exc:
            raise ValidationError(f"bad date: {data['played_at']!r}") from exc
        try:
            duration = int(float(data["duration_sec"]))
        except (TypeError, ValueError) as exc:
            raise ValidationError(f"bad duration: {data['duration_sec']!r}") from exc
        if duration <= 0:
            raise ValidationError(f"duration must be positive, got {duration}")
        return cls(
            played_at=played_at,
            track=str(data["track"]).strip(),
            artist=str(data["artist"]).strip(),
            genre=str(data["genre"]).strip().title(),
            duration_sec=duration,
        )

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["played_at"] = self.played_at.isoformat()
        return d
