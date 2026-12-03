"""MusicPulse - analysis functions (pandas) used by main.py and dashboard.py."""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).parent
DATA_FILE = BASE / "data" / "listening_history.csv"
EXTERNAL_FILE = BASE / "data" / "external_genre_popularity.csv"


def load_data(path=DATA_FILE):
    """Step 1: read the raw CSV file."""
    return pd.read_csv(path)


def clean_data(df):
    """Step 2: prepare the data (remove duplicates, empty values, fix types)."""
    df = df.copy()
    df = df.drop_duplicates()
    df["user"] = df["user"].replace("", pd.NA)
    df = df.dropna(subset=["user", "song", "minutes_played"])
    df["minutes_played"] = df["minutes_played"].astype(float)
    df["hour"] = df["hour"].astype(int)
    df["date"] = pd.to_datetime(df["date"])
    return df.reset_index(drop=True)


def top_songs(df, n=5):
    """Most played songs."""
    return df.groupby(["song", "artist"]).size().sort_values(ascending=False).head(n)


def top_artists(df, n=5):
    return df["artist"].value_counts().head(n)


def genre_share(df):
    """Share (%) of plays per genre."""
    return (df["genre"].value_counts(normalize=True) * 100).round(1)


def minutes_per_user(df):
    return df.groupby("user")["minutes_played"].sum().round(1).sort_values(ascending=False)


def plays_by_hour(df):
    return df.groupby("hour").size().reindex(range(24), fill_value=0)


def time_of_day(df):
    """Group hours into Night / Morning / Afternoon / Evening."""
    bins = [-1, 5, 11, 17, 23]
    labels = ["Night", "Morning", "Afternoon", "Evening"]
    return pd.cut(df["hour"], bins=bins, labels=labels).value_counts().reindex(labels)


def compare_with_external(df, external_path=EXTERNAL_FILE):
    """Compare our genre share with the external (global) genre share."""
    ext = pd.read_csv(external_path).set_index("genre")["global_share_percent"]
    ours = genre_share(df).rename("our_share_percent")
    out = pd.concat([ours, ext], axis=1).fillna(0)
    out["difference"] = (out["our_share_percent"] - out["global_share_percent"]).round(1)
    return out.sort_values("difference", ascending=False)


def summary(df):
    return {
        "Total users": df["user"].nunique(),
        "Total plays": len(df),
        "Total minutes": round(df["minutes_played"].sum(), 1),
        "Unique songs": df["song"].nunique(),
        "Top genre": genre_share(df).idxmax(),
        "Top song": top_songs(df, 1).index[0][0],
    }


def main_findings(df):
    """Auto-generated sentences for the 'main findings' slide."""
    comp = compare_with_external(df)
    peak_hour = int(plays_by_hour(df).idxmax())
    return [
        f"Most played song: {top_songs(df, 1).index[0][0]}.",
        f"Most popular genre: {genre_share(df).idxmax()} ({genre_share(df).max()}% of plays).",
        f"Most active user: {minutes_per_user(df).idxmax()} ({minutes_per_user(df).max()} minutes).",
        f"Peak listening hour: {peak_hour}:00.",
        f"Compared with global data, our group listens MORE to {comp.index[0]} "
        f"(+{comp['difference'].iloc[0]} points) and LESS to {comp.index[-1]} "
        f"({comp['difference'].iloc[-1]} points).",
    ]
