
import streamlit as st

st.set_page_config(
    page_title="MOODI",
    page_icon="🌙",
    layout="centered"
)

# APP DESIGN
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff1f8, #eee7ff);
}
.block-container {
    max-width: 650px;
    padding-top: 3rem;
}
h1, h2, h3, p, label {
    color: #49345f;
}
.stButton button {
    background-color: #b994dc;
    color: white;
    border-radius: 20px;
    border: none;
    padding: 12px 25px;
    width: 100%;
}
.card {
    background: white;
    padding: 22px;
    border-radius: 20px;
    margin: 12px 0;
    box-shadow: 0 3px 15px #d9c8e8;
}
</style>
""", unsafe_allow_html=True)

# SCREEN MEMORY
if "page" not in st.session_state:
    st.session_state.page = "home"

if "mood" not in st.session_state:
    st.session_state.mood = ""

if "feeling" not in st.session_state:
    st.session_state.feeling = ""

# NAVIGATION
def go(page):
    st.session_state.page = page

# HOME SCREEN
if st.session_state.page == "home":

    st.write("")
    st.write("🌙 ✨")
    st.title("MOODI")
    st.subheader("Your Personal Mood Companion")

    st.markdown("""
    <div class="card">
    A little space for your feelings.

    Understand your mood, discover music
    and take a moment for yourself.
    </div>
    """, unsafe_allow_html=True)

    if st.button("Get Started ✨"):
        go("mood")
        st.rerun()

# MOOD SCREEN
elif st.session_state.page == "mood":

    st.title("How are you feeling? 💗")
    st.write("Choose the mood that describes you today.")

    mood = st.radio(
        "Select your mood:",
        ["Happy 😊", "Sad 💙", "Neutral 🌿"]
    )

    feeling = st.text_area(
        "Tell MOODI more about your day:",
        placeholder="Write your thoughts here..."
    )

    if st.button("Continue →"):
        st.session_state.mood = mood
        st.session_state.feeling = feeling
        go("analysis")
        st.rerun()

    if st.button("← Back to Home"):
        go("home")
        st.rerun()

# ANALYSIS SCREEN
elif st.session_state.page == "analysis":

    st.title("Your Mood Results ✨")

    mood = st.session_state.mood

    st.markdown(
        f'<div class="card"><h2>{mood}</h2>'
        '<p>Your selected mood today.</p></div>',
        unsafe_allow_html=True
    )

    messages = {
        "Happy 😊": "Keep enjoying the little things!",
        "Sad 💙": "Take things one step at a time. "
                  "It's okay to have difficult days.",
        "Neutral 🌿": "Take a moment to relax and "
                      "check in with yourself."
    }

    st.info(messages.get(mood, "Take care of yourself."))

    st.subheader("Your thoughts")
    st.write(st.session_state.feeling or "No additional thoughts added.")

    if st.button("Discover Your Music 🎵"):
        go("music")
        st.rerun()

    if st.button("← Back"):
        go("mood")
        st.rerun()

# MUSIC SCREEN
elif st.session_state.page == "music":

    st.title("Music For Your Mood 🎵")
    st.write("A little playlist selected for you.")

    playlists = {
        "Happy 😊": [
            "Happy - Pharrell Williams",
            "Good Life - OneRepublic",
            "Count on Me - Bruno Mars"
        ],
        "Sad 💙": [
            "Fix You - Coldplay",
            "Photograph - Ed Sheeran",
            "The Night We Met - Lord Huron"
        ],
        "Neutral 🌿": [
            "Yellow - Coldplay",
            "Sunflower - Post Malone",
            "Perfect - Ed Sheeran"
        ]
    }

    for song in playlists.get(st.session_state.mood, []):
        st.markdown(
            f'<div class="card">🎧 {song}</div>',
            unsafe_allow_html=True
        )

    if st.button("Open Mood Journal 📖"):
        go("journal")
        st.rerun()

    if st.button("← Back"):
        go("analysis")
        st.rerun()

# JOURNAL SCREEN
elif st.session_state.page == "journal":

    st.title("My Mood Journal 📖")
    st.write("A small space to reflect on your day.")

    st.write("Today's mood:", st.session_state.mood)

    st.text_area(
        "Your journal entry:",
        value=st.session_state.feeling,
        key="journal_entry"
    )

    if st.button("Finish ✨"):
        st.success("Thank you for checking in with MOODI!")
        go("home")
        st.rerun()

    if st.button("← Back"):
        go("music")
        st.rerun()

st.divider()
st.caption("MOODI 🌙 | Your feelings matter.")
