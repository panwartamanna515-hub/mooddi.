import streamlit as st

st.set_page_config(
    page_title="MOODI",
    page_icon="🌙"
)

st.title("🌙 MOODI")
st.subheader("Your Personal Mood Companion")

st.write("A little space to understand how you feel.")

st.divider()

st.header("How are you feeling today?")

feeling = st.text_area(
    "Tell me about your day:"
)

if st.button("Analyse My Mood"):

    text = feeling.lower()

    if any(word in text for word in
           ["happy", "excited", "joy", "great"]):

        st.success("Your mood: HAPPY 😊")
        st.write("Keep enjoying the little things!")

        st.subheader("Music for you 🎵")
        st.write("1. Happy - Pharrell Williams")
        st.write("2. Good Life - OneRepublic")

    elif any(word in text for word in
             ["sad", "lonely", "upset", "tired"]):

        st.info("Your mood: SAD 💙")
        st.write("Take a moment for yourself. "
                 "It's okay to have difficult days.")

        st.subheader("Music for you 🎵")
        st.write("1. Fix You - Coldplay")
        st.write("2. The Night We Met - Lord Huron")

    else:

        st.info("Your mood: NEUTRAL 🌿")
        st.write("Take a breath and enjoy your moment.")

        st.subheader("Music for you 🎵")
        st.write("1. Yellow - Coldplay")
        st.write("2. Sunflower - Post Malone")
