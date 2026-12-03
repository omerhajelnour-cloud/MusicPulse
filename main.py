"""MusicPulse - Personal Music Listening Analytics (console program).

Option 1: enter listening data by hand (original program).
Option 2: run the full analytics report on the CSV dataset and save charts.
"""
import analysis as an
import charts


def manual_entry():
    print("==============================")
    print("     MUSIC LISTENING ANALYTICS")
    print("==============================")

    NoOfUsers = int(input("Enter the number of users: "))
    Music_List = []
    Total_songs = 0

    for i in range(NoOfUsers):
        print("\n========== USER", i + 1, "==========")
        User_name = input("Enter user name: ")
        NoOfSongs = int(input("Enter the number of songs: "))
        User_songs = []

        print("\nEnter song details:")
        for song in range(NoOfSongs):
            Song_name = input("Enter song name: ")
            User_songs.append(Song_name)
            Total_songs += 1

        Music_List.append([User_name, User_songs])

    print("\n========== MUSIC RECORDS ==========")
    for music in Music_List:
        print("\nUser Name:", music[0])
        print("Listening History:")
        for song in music[1]:
            print("-", song)
        print("Total Songs Played:", len(music[1]))
        print("-----------------------------")

    print("\n========== MUSIC SUMMARY ==========")
    print("Total Users:", len(Music_List))
    print("Total Songs Played:", Total_songs)
    print("\nMusic analytics completed successfully!")


def full_report():
    raw = an.load_data()
    df = an.clean_data(raw)
    print(f"\nRows before cleaning: {len(raw)} | after cleaning: {len(df)}")

    print("\n===== SUMMARY =====")
    for k, v in an.summary(df).items():
        print(f"{k}: {v}")

    print("\n===== TOP 5 SONGS =====")
    print(an.top_songs(df).to_string())

    print("\n===== GENRE SHARE (%) =====")
    print(an.genre_share(df).to_string())

    print("\n===== MINUTES PER USER =====")
    print(an.minutes_per_user(df).to_string())

    print("\n===== COMPARISON WITH EXTERNAL DATA =====")
    print(an.compare_with_external(df).to_string())

    print("\n===== MAIN FINDINGS =====")
    for line in an.main_findings(df):
        print("-", line)

    files = charts.save_all(df)
    print("\nCharts saved in the charts/ folder:", ", ".join(files))
    print("Run the dashboard with:  streamlit run dashboard.py")


if __name__ == "__main__":
    print("1) Enter data manually")
    print("2) Full analytics report (CSV dataset)")
    choice = input("Choose 1 or 2: ").strip()
    if choice == "1":
        manual_entry()
    else:
        full_report()
