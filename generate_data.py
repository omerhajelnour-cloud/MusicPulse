"""Creates the sample dataset data/listening_history.csv (run once)."""
import csv
import random

random.seed(42)

USERS = ["Aysha", "Sravani", "Shruthi", "Jyothinya", "Omar"]
SONGS = [
    ("Blinding Lights", "The Weeknd", "Pop"),
    ("Shape of You", "Ed Sheeran", "Pop"),
    ("Levitating", "Dua Lipa", "Pop"),
    ("Believer", "Imagine Dragons", "Rock"),
    ("Bohemian Rhapsody", "Queen", "Rock"),
    ("Numb", "Linkin Park", "Rock"),
    ("Lose Yourself", "Eminem", "Hip-Hop"),
    ("God's Plan", "Drake", "Hip-Hop"),
    ("Kun Faya Kun", "A. R. Rahman", "Bollywood"),
    ("Tum Hi Ho", "Arijit Singh", "Bollywood"),
    ("Kesariya", "Arijit Singh", "Bollywood"),
    ("Naatu Naatu", "Rahul Sipligunj", "Telugu"),
    ("Butta Bomma", "Armaan Malik", "Telugu"),
    ("Strangers", "Kenya Grace", "Electronic"),
    ("Lean On", "Major Lazer", "Electronic"),
]
# each user prefers some genres, so the data has patterns to find
FAVOURITES = {
    "Aysha": ["Telugu", "Bollywood"],
    "Sravani": ["Pop", "Telugu"],
    "Shruthi": ["Bollywood", "Pop"],
    "Jyothinya": ["Rock", "Electronic"],
    "Omar": ["Hip-Hop", "Pop", "Rock"],
}

rows = []
for user in USERS:
    for _ in range(60):
        weights = [4 if s[2] in FAVOURITES[user] else 1 for s in SONGS]
        song, artist, genre = random.choices(SONGS, weights)[0]
        day = random.randint(1, 28)
        hour = random.choices(range(24), [1]*6 + [2]*6 + [3]*6 + [6]*6)[0]
        minutes = round(random.uniform(1.5, 4.5), 1)
        rows.append([user, song, artist, genre, f"2026-11-{day:02d}", hour, minutes])

# add a few dirty rows on purpose (shown in the "preparing data" step)
rows.append(["Omar", "Believer", "Imagine Dragons", "Rock", "2026-11-05", 20, ""])
rows.append(["", "Numb", "Linkin Park", "Rock", "2026-11-06", 21, 3.5])
rows.append(rows[0][:])  # exact duplicate
random.shuffle(rows)

with open("data/listening_history.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["user", "song", "artist", "genre", "date", "hour", "minutes_played"])
    w.writerows(rows)

print("Created data/listening_history.csv with", len(rows), "rows")
