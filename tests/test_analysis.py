import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent))
import analysis as an


def sample():
    return pd.DataFrame({
        "user": ["A", "A", "B", "B", "", "A"],
        "song": ["s1", "s1", "s2", "s1", "s3", "s1"],
        "artist": ["x", "x", "y", "x", "z", "x"],
        "genre": ["Pop", "Pop", "Rock", "Pop", "Rock", "Pop"],
        "date": ["2026-11-01"] * 6,
        "hour": [8, 8, 20, 21, 22, 8],
        "minutes_played": [3.0, 3.0, 2.0, 4.0, 3.0, None],
    })


def test_clean_removes_duplicates_and_empty():
    df = an.clean_data(sample())
    assert len(df) == 3          # 1 duplicate, 1 empty user, 1 missing minutes
    assert df["user"].isin(["A", "B"]).all()


def test_top_song():
    df = an.clean_data(sample())
    assert an.top_songs(df, 1).index[0][0] == "s1"


def test_genre_share_sums_to_100():
    df = an.clean_data(sample())
    assert abs(an.genre_share(df).sum() - 100) < 0.2


def test_external_comparison_has_difference():
    df = an.clean_data(an.load_data())
    comp = an.compare_with_external(df)
    assert "difference" in comp.columns
