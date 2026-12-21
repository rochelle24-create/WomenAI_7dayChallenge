from pathlib import Path

import streamlit as st

VIDEO = Path(__file__).resolve().parent.parent / "Day5-Kling" / "453ebeaa-kling_20261220_VIDEO_The_exact__616_0_1.mp4"

st.set_page_config(page_title="WomenAI: Day 5 Kling Video", page_icon="🎬")

st.title("WomenAI: 7-Day Challenge")
st.subheader("Day 5: Kling video")
st.write("Made during the week-long challenge: a short video created with Kling AI.")

st.video(str(VIDEO))
