"""MusicPulse - makes the charts (matplotlib) and saves them in charts/."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import analysis as an

OUT = Path(__file__).parent / "charts"


def _save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=150)
    plt.close(fig)


def fig_top_songs(df):
    s = an.top_songs(df, 5)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh([i[0] for i in s.index][::-1], s.values[::-1], color="#1DB954")
    ax.set_title("Top 5 Most Played Songs")
    ax.set_xlabel("Plays")
    return fig


def fig_genre_share(df):
    g = an.genre_share(df)
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(g.values, labels=g.index, autopct="%1.0f%%", startangle=90)
    ax.set_title("Genre Share")
    return fig


def fig_minutes_per_user(df):
    m = an.minutes_per_user(df)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(m.index, m.values, color="#191414")
    ax.set_title("Listening Minutes per User")
    ax.set_ylabel("Minutes")
    return fig


def fig_plays_by_hour(df):
    h = an.plays_by_hour(df)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(h.index, h.values, marker="o", color="#1DB954")
    ax.set_title("Plays by Hour of Day")
    ax.set_xlabel("Hour")
    ax.set_ylabel("Plays")
    ax.set_xticks(range(0, 24, 2))
    return fig


def fig_external(df):
    c = an.compare_with_external(df)[["our_share_percent", "global_share_percent"]]
    fig, ax = plt.subplots(figsize=(8, 4))
    c.plot(kind="bar", ax=ax, color=["#1DB954", "#999999"])
    ax.set_title("Our Genre Share vs External (Global) Data")
    ax.set_ylabel("Share (%)")
    ax.set_xlabel("")
    plt.setp(ax.get_xticklabels(), rotation=0)
    ax.legend(["Our group", "Global"])
    return fig


ALL = {
    "top_songs.png": fig_top_songs,
    "genre_share.png": fig_genre_share,
    "minutes_per_user.png": fig_minutes_per_user,
    "plays_by_hour.png": fig_plays_by_hour,
    "external_comparison.png": fig_external,
}


def save_all(df):
    for name, fn in ALL.items():
        _save(fn(df), name)
    return list(ALL)
