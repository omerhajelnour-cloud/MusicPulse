# MusicPulse - Personal Music Listening Analytics

Team T05 | KLU BCA | Python project

MusicPulse analyses music listening history (users, songs, artists, genres, hours, minutes),
finds patterns, compares them with external (global) genre data and shows everything in a dashboard.

## Project files
| File | Purpose |
|---|---|
| `generate_data.py` | creates the sample dataset `data/listening_history.csv` |
| `analysis.py` | load, clean (prepare) and analyse the data with pandas |
| `charts.py` | makes the charts with matplotlib (saved in `charts/`) |
| `main.py` | console program: manual entry + full analytics report |
| `dashboard.py` | Streamlit dashboard |
| `tests/test_analysis.py` | automatic tests (pytest) |
| `data/external_genre_popularity.csv` | external data used for comparison (sample values) |

## How to run
```
py -m pip install -r requirements.txt
py generate_data.py
py main.py
py -m streamlit run dashboard.py
py -m pytest
```

## Workflow (matches the review outline)
1. Project idea  2. Sample dataset  3. Preparing data (duplicates, empty values)
4. What to find out (top songs, genres, peak hour, minutes per user)
5. Charts  6. Main findings  7. External data comparison  8. Dashboard  9. Conclusion

## Note
The external genre values are sample numbers for the comparison step. Replace them with real
data from a public source (for example an annual music industry report) before the final review.
