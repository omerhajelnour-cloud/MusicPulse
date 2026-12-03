"""MusicPulse - Streamlit dashboard.  Run:  streamlit run dashboard.py"""
import streamlit as st

import analysis as an
import charts

st.set_page_config(page_title="MusicPulse", page_icon="🎵", layout="wide")
st.title("🎵 MusicPulse - Personal Music Listening Analytics")

df = an.clean_data(an.load_data())

users = ["All"] + sorted(df["user"].unique())
genres = sorted(df["genre"].unique())
st.sidebar.header("Filters")
user = st.sidebar.selectbox("User", users)
chosen = st.sidebar.multiselect("Genre", genres, default=genres)

view = df[df["genre"].isin(chosen)]
if user != "All":
    view = view[view["user"] == user]

if view.empty:
    st.warning("No data for this filter.")
    st.stop()

s = an.summary(view)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total plays", s["Total plays"])
c2.metric("Total minutes", s["Total minutes"])
c3.metric("Top genre", s["Top genre"])
c4.metric("Top song", s["Top song"])

left, right = st.columns(2)
left.pyplot(charts.fig_top_songs(view))
right.pyplot(charts.fig_genre_share(view))
left.pyplot(charts.fig_plays_by_hour(view))
right.pyplot(charts.fig_minutes_per_user(view))

st.subheader("Comparison with external (global) data")
st.pyplot(charts.fig_external(view))
st.dataframe(an.compare_with_external(view))

st.subheader("Main findings")
for line in an.main_findings(view):
    st.write("•", line)

with st.expander("Show cleaned data"):
    st.dataframe(view)
