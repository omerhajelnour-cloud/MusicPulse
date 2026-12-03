"""External data, API and fallback (Member 5).

Tries the free iTunes Search API (no key needed). If the network fails or
the song is not found, it falls back to a local sample file so the project
always works offline.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

API_URL = "https://itunes.apple.com/search"
FALLBACK_FILE = Path(__file__).resolve().parent.parent / "data" / "sample_metadata.json"


def fetch_from_api(artist: str, track: str, timeout: float = 5.0) -> dict | None:
    """Ask the API for track metadata. Returns None on any failure."""
    query = urllib.parse.urlencode({"term": f"{artist} {track}", "entity": "song", "limit": 1})
    try:
        with urllib.request.urlopen(f"{API_URL}?{query}", timeout=timeout) as resp:
            payload = json.load(resp)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
        return None
    results = payload.get("results") or []
    if not results:
        return None
    r = results[0]
    return {
        "album": r.get("collectionName"),
        "release_year": int(r["releaseDate"][:4]) if r.get("releaseDate") else None,
        "source": "api",
    }


def load_fallback(path: Path = FALLBACK_FILE) -> dict:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def get_metadata(artist: str, track: str, use_api: bool = True, fallback: dict | None = None) -> dict:
    """API first, then the local sample file, then an empty result."""
    if use_api:
        found = fetch_from_api(artist, track)
        if found:
            return found
    fallback = load_fallback() if fallback is None else fallback
    entry = fallback.get(f"{artist}|{track}")
    if entry:
        return {**entry, "source": "fallback"}
    return {"album": None, "release_year": None, "source": "none"}


def enrich(df: pd.DataFrame, use_api: bool = True) -> pd.DataFrame:
    """Add album and release_year columns using unique (artist, track) pairs only."""
    fallback = load_fallback()
    pairs = df[["artist", "track"]].drop_duplicates()
    rows = []
    for artist, track in pairs.itertuples(index=False):
        meta = get_metadata(artist, track, use_api=use_api, fallback=fallback)
        rows.append({"artist": artist, "track": track, **meta})
    meta_df = pd.DataFrame(rows)
    return df.merge(meta_df, on=["artist", "track"], how="left")
