import streamlit as st

st.set_page_config(
    page_title="UFC Shorts Studio",
    page_icon="🥊",
    layout="centered"
)

st.title("🥊 UFC Shorts Studio")
st.caption("Create your next UFC YouTube Short")

st.subheader("1. Fight information")

fighter1 = st.text_input("First fighter")
fighter2 = st.text_input("Second fighter")
winner = st.text_input("Winner")

st.subheader("2. Video source")

url = st.text_input("Official or licensed video URL")

st.subheader("3. Your selected moments")

moments = [
    "Face-off",
    "Fighter 1 walkout",
    "Fighter 2 walkout",
    "Best fight moment 1",
    "Best fight moment 2",
    "Best fight moment 3",
    "Winner announcement"
]

for moment in moments:
    st.text_input(moment, key=moment)

st.subheader("4. Short settings")

duration = st.slider("Video duration", 20, 60, 45)

st.selectbox(
    "Language",
    ["English"]
)

st.selectbox(
    "Audio",
    ["Original fight audio"]
)

st.selectbox(
    "Format",
    ["1080 × 1920 (YouTube Shorts)"]
)

if st.button("GENERATE EDITING PLAN"):
    st.subheader("Your editing plan")

    st.write(f"Fight: {fighter1} vs {fighter2}")
    st.write(f"Winner: {winner}")
    st.write(f"Target duration: {duration} seconds")

    st.write("### Suggested video structure")

    for moment in moments:
        value = st.session_state.get(moment, "")
        if value:
            st.write(f"**{moment}:** {value}")

    st.success("Editing plan created!")
    st.info(
        "Use official or licensed footage. "
        "This version creates an editing plan, "
        "not a finished video."
    )
