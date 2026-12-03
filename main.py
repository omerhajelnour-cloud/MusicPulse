"""Run MusicPulse: python -m src.main"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import analysis, charts, external, loader


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="MusicPulse - personal music listening analytics")
    parser.add_argument("--data", default="data/listening_history.json", help="path to .json or .csv file")
    parser.add_argument("--out", default="charts", help="folder for chart images")
    parser.add_argument("--api", action="store_true", help="fetch album/year from the online API")
    args = parser.parse_args(argv)

    try:
        listens, errors = loader.load_history(args.data)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}")
        return 1

    if errors:
        print(f"Skipped {len(errors)} invalid record(s):")
        for e in errors[:5]:
            print("  -", e)
    if not listens:
        print("No valid records found.")
        return 1

    df = analysis.to_dataframe(listens)
    s = analysis.summary(df)

    print("\n=== MusicPulse Summary ===")
    for key, value in s.items():
        print(f"{key.replace('_', ' ').title():<24} {value}")

    print("\nTop artists:\n", analysis.top_artists(df))
    print("\nTop tracks:\n", analysis.top_tracks(df))
    print("\nGenre share (%):\n", analysis.genre_share(df))

    df = external.enrich(df, use_api=args.api)
    source = df["album"].notna().sum()
    print(f"\nMetadata attached to {source} of {len(df)} plays "
          f"({'API with fallback' if args.api else 'offline fallback'}).")

    paths = charts.make_all(df, Path(args.out))
    print("\nCharts saved:")
    for p in paths:
        print("  -", p)

    print("\nInsights:")
    for line in charts.interpret(df):
        print("  *", line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
