import streamlit as st
import requests

st.set_page_config(
    page_title="UFC Shorts AI Studio",
    page_icon="🥊",
    layout="centered"
)

st.title("🥊 UFC SHORTS AI STUDIO")
st.caption("Find fights and prepare your next YouTube Short")

fight = st.text_input(
    "Enter UFC fight",
    placeholder="Alex Pereira vs Jiri Prochazka"
)

if st.button("SEARCH UFC VIDEOS", use_container_width=True):
    if not fight.strip():
        st.warning("Enter a fight first.")
    else:
        query = fight + " UFC official face off walkout highlights"
        url = "https://www.youtube.com/results"
        st.session_state["query"] = query
        st.session_state["search_url"] = (
            "https://www.youtube.com/results?search_query="
            + requests.utils.quote(query)
        )

if "search_url" in st.session_state:
    st.success("Search prepared!")
    st.link_button(
        "OPEN UFC VIDEO RESULTS",
        st.session_state["search_url"],
        use_container_width=True
    )

st.divider()

st.subheader("🎬 SHORT SETTINGS")

duration = st.select_slider(
    "Video duration",
    options=[30, 35, 40, 45, 50, 55, 60],
    value=45
)

st.write("Video structure:")
st.write("1. Face-off")
st.write("2. Fighter walkouts")
st.write("3. Best fight moments")
st.write("4. Winner announcement")

st.write("Format: 1080 × 1920")
st.write("Captions: English")
st.write("Audio: Original fight audio")
st.write("AI voice: OFF")

st.info(
    "This version searches for video sources. "
    "Use only footage you own or are authorized to edit. "
    "It does not yet render a finished MP4."
)
