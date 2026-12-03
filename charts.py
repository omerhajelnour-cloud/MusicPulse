"""Charts and interpretation with Matplotlib / Seaborn (Member 4)."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save files without opening a window
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from . import analysis

sns.set_theme(style="whitegrid")


def _save(fig, out_dir: Path, name: str) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / name
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def chart_top_artists(df: pd.DataFrame, out_dir: Path, n: int = 8) -> Path:
    data = analysis.top_artists(df, n).iloc[::-1]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(data.index, data["plays"], color="#7C3AED")
    ax.set_title("Top Artists by Play Count")
    ax.set_xlabel("Number of plays")
    ax.set_ylabel("Artist")
    for i, v in enumerate(data["plays"]):
        ax.text(v + 0.3, i, str(v), va="center")
    return _save(fig, out_dir, "top_artists.png")


def chart_genre_share(df: pd.DataFrame, out_dir: Path) -> Path:
    data = analysis.genre_share(df)
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(data.values, labels=data.index, autopct="%1.1f%%", startangle=90,
           colors=sns.color_palette("pastel", len(data)))
    ax.set_title("Genre Share of Listening Time")
    return _save(fig, out_dir, "genre_share.png")


def chart_daily_hours(df: pd.DataFrame, out_dir: Path) -> Path:
    daily = analysis.hours_per_day(df)
    trend = analysis.moving_average(daily, 7)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(daily.index, daily.values, color="#C4B5FD", label="Daily hours")
    ax.plot(trend.index, trend.values, color="#7C3AED", linewidth=2.5, label="7-day average")
    ax.set_title("Listening Hours per Day")
    ax.set_xlabel("Date")
    ax.set_ylabel("Hours")
    ax.legend()
    fig.autofmt_xdate()
    return _save(fig, out_dir, "daily_hours.png")


def chart_hour_heatmap(df: pd.DataFrame, out_dir: Path) -> Path:
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    pivot = df.pivot_table(index="weekday", columns="hour", values="track", aggfunc="count", fill_value=0)
    pivot = pivot.reindex(order).fillna(0)
    fig, ax = plt.subplots(figsize=(11, 4.5))
    sns.heatmap(pivot, cmap="Purples", ax=ax, cbar_kws={"label": "Plays"})
    ax.set_title("When Do You Listen? (plays by weekday and hour)")
    ax.set_xlabel("Hour of day")
    ax.set_ylabel("Weekday")
    return _save(fig, out_dir, "hour_heatmap.png")


def make_all(df: pd.DataFrame, out_dir: str | Path) -> list[Path]:
    out = Path(out_dir)
    return [
        chart_top_artists(df, out),
        chart_genre_share(df, out),
        chart_daily_hours(df, out),
        chart_hour_heatmap(df, out),
    ]


def interpret(df: pd.DataFrame) -> list[str]:
    """Plain-English insights that go with the charts."""
    top = analysis.top_artists(df, 1)
    genres = analysis.genre_share(df)
    s = analysis.summary(df)
    return [
        f"Most played artist: {top.index[0]} ({int(top.iloc[0]['plays'])} plays).",
        f"Favourite genre: {genres.index[0]} ({genres.iloc[0]}% of listening time).",
        f"You listen about {s['avg_hours_per_day']} hours per day on average.",
        f"Your peak listening hour is {s['peak_hour']}:00.",
    ]
