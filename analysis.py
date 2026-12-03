"""Data analysis and calculations with NumPy and Pandas (Member 3)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .models import Listen


def to_dataframe(listens: list[Listen]) -> pd.DataFrame:
    """Turn Listen objects into a DataFrame with helper columns."""
    df = pd.DataFrame([x.to_dict() for x in listens])
    if df.empty:
        return df
    df["played_at"] = pd.to_datetime(df["played_at"])
    df["minutes"] = df["duration_sec"] / 60
    df["date"] = df["played_at"].dt.date
    df["hour"] = df["played_at"].dt.hour
    df["weekday"] = df["played_at"].dt.day_name()
    return df


def top_artists(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    """Top n artists by play count, with total listening hours."""
    g = df.groupby("artist").agg(plays=("track", "count"), hours=("minutes", lambda s: s.sum() / 60))
    return g.sort_values(["plays", "hours"], ascending=False).head(n).round(2)


def top_tracks(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    g = df.groupby(["track", "artist"]).size().rename("plays").reset_index()
    return g.sort_values("plays", ascending=False).head(n).reset_index(drop=True)


def genre_share(df: pd.DataFrame) -> pd.Series:
    """Percentage of listening time per genre."""
    minutes = df.groupby("genre")["minutes"].sum()
    return (minutes / minutes.sum() * 100).sort_values(ascending=False).round(1)


def hours_per_day(df: pd.DataFrame) -> pd.Series:
    """Total listening hours for each calendar day (missing days filled with 0)."""
    daily = df.groupby("date")["minutes"].sum() / 60
    daily.index = pd.to_datetime(daily.index)
    full = pd.date_range(daily.index.min(), daily.index.max(), freq="D")
    return daily.reindex(full, fill_value=0).round(2)


def peak_hour(df: pd.DataFrame) -> int:
    """Hour of the day (0-23) with the most plays."""
    return int(df["hour"].value_counts().idxmax())


def moving_average(series: pd.Series, window: int = 7) -> pd.Series:
    return series.rolling(window=window, min_periods=1).mean().round(2)


def summary(df: pd.DataFrame) -> dict:
    """Key numbers using NumPy for the statistics."""
    mins = df["minutes"].to_numpy()
    daily = hours_per_day(df).to_numpy()
    return {
        "total_plays": int(len(df)),
        "total_hours": round(float(mins.sum() / 60), 2),
        "unique_artists": int(df["artist"].nunique()),
        "unique_tracks": int(df["track"].nunique()),
        "avg_track_minutes": round(float(np.mean(mins)), 2),
        "median_track_minutes": round(float(np.median(mins)), 2),
        "avg_hours_per_day": round(float(np.mean(daily)), 2),
        "peak_hour": peak_hour(df),
    }
