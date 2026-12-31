import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="MOODI | Your Personal Mood Companion",
    page_icon="🌙",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #fff5f7;
    color: #30232a;
}
h1, h2, h3, p, label {
    color: #30232a !important;
}
section[data-testid="stSidebar"] {
    background: #f9e1e9;
}
.stButton button {
    background: #e9a9bd;
    color: #30232a;
    border: none;
    border-radius: 12px;
    padding: 10px 22px;
}
.stButton button:hover {
    background: #d98da8;
    color: white;
}
.card {
    background: white;
    padding: 22px;
    border-radius: 18px;
    margin: 10px 0;
    border: 1px solid #f2dce4;
}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "mood" not in st.session_state:
    st.session_state.mood = ""

if "history" not in st.session_state:
    st.session_state.history = []

if "journal" not in st.session_state:
    st.session_state.journal = []

st.sidebar.title("MOODI 🌙")
st.sidebar.caption("Your Personal Mood Companion")

pages = [
    "Home",
    "Mood Check-in",
    "Mood Insights",
    "Music",
    "Activities",
    "Mood Journal"
]

st.sidebar.markdown("---")

for page in pages:
    if st.sidebar.button(page, use_container_width=True):

        if st.session_state.page == "Home":

    st.title("MOODI 🌙")
    st.subheader("Your Personal Mood Companion")

    st.markdown("""
    <div class="card">
    <h2>A little pause, just for you.</h2>
    <p>Understand your feelings, explore activities and find
    small ways to care for yourself.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Your daily reminder")
    st.info("You don't have to have everything figured out today.")

    if st.button("Check in with your mood"):
        st.session_state.page = "Mood Check-in"
        st.rerun()

elif st.session_state.page == "Mood Check-in":

    st.title("How are you feeling today?")
    st.write("Choose the mood that best describes how you feel right now.")

    moods = [
        "Happy", "Sad", "Anxious", "Calm",
        "Angry", "Frustrated", "Overwhelmed",
        "Excited", "Bored", "Lonely",
        "Motivated", "Tired", "Confused",
        "Grateful", "Stressed"
    ]

    selected_mood = st.selectbox(
        "Select your mood",
        moods
    )

    feeling = st.text_area(
        "Would you like to describe how you feel?",
        placeholder="Write anything on your mind..."
    )

    if st.button("Save my mood"):
        st.session_state.mood = selected_mood

        st.session_state.history.append({
            "mood": selected_mood,
            "date": datetime.now().strftime("%d %b %Y"),
            "feeling": feeling
        })

        st.success("Your mood has been saved.")
        st.write("You can now explore your personalised suggestions below.")
        st.session_state.page = page
        st.rerun()

st.sidebar.markdown("---")

elif st.session_state.page == "Mood Insights":

    st.title("Your Mood Insights")
    st.write("A little reflection on how you've been feeling.")

    if st.session_state.history:
        st.metric("Total mood check-ins", len(st.session_state.history))

        latest = st.session_state.history[-1]
        st.subheader("Your latest mood")
        st.success(latest["mood"])
        st.caption("Recorded on " + latest["date"])

        st.subheader("Your mood history")

        for item in reversed(st.session_state.history):
            st.markdown(
                f"<div class='card'><b>{item['mood']}</b>"
                f"<br>{item['date']}</div>",
                unsafe_allow_html=True
            )
    else:
        st.info("Complete your first mood check-in to see your insights.")


elif st.session_state.page == "Music":

    st.title("Your Mood, Your Music")
    st.write("Explore music suggestions for different moods.")

    playlists = {
        "Happy": [
            "Happy – Pharrell Williams",
            "Count on Me – Bruno Mars",
            "Walking on Sunshine – Katrina and the Waves"
        ],
        "Sad": [
            "Fix You – Coldplay",
            "The Night We Met – Lord Huron",
            "Here Comes the Sun – The Beatles"
        ],
        "Anxious": [
            "Weightless – Marconi Union",
            "Bloom – The Paper Kites",
            "Sunset Lover – Petit Biscuit"
        ],
        "Calm": [
            "River Flows in You – Yiruma",
            "Experience – Ludovico Einaudi",
            "A Walk – Tycho"
        ],
        "Angry": [
            "Unstoppable – Sia",
            "Believer – Imagine Dragons",
            "Dog Days Are Over – Florence + The Machine"
        ],
        "Frustrated": [
            "Good Life – OneRepublic",
            "Brave – Sara Bareilles",
            "The Climb – Miley Cyrus"
        ],
        "Overwhelmed": [
            "Holocene – Bon Iver",
            "Yellow – Coldplay",
            "Sparks – Coldplay"
        ],
        "Excited": [
            "Levitating – Dua Lipa",
            "Firework – Katy Perry",
            "Can't Stop the Feeling! – Justin Timberlake"
        ],
        "Bored": [
            "As It Was – Harry Styles",
            "Adventure of a Lifetime – Coldplay",
            "Dance The Night – Dua Lipa"
        ],
        "Lonely": [
            "Count on Me – Bruno Mars",
            "Vienna – Billy Joel",
            "You've Got a Friend – Carole King"
        ],
        "Motivated": [
            "Hall of Fame – The Script",
            "The Nights – Avicii",
            "On Top of the World – Imagine Dragons"
        ],
        "Tired": [
            "Sunset Lover – Petit Biscuit",
            "Yellow – Coldplay",
            "Banana Pancakes – Jack Johnson"
        ],
        "Confused": [
            "Vienna – Billy Joel",
            "Rivers and Roads – The Head and the Heart",
            "Holocene – Bon Iver"
        ],
        "Grateful": [
            "Beautiful Day – U2",
            "What a Wonderful World – Louis Armstrong",
            "Three Little Birds – Bob Marley"
        ],
        "Stressed": [
            "Weightless – Marconi Union",
            "Bloom – The Paper Kites",
            "Clair de Lune – Debussy"
        ]
    }

    mood_choice = st.selectbox(
        "Choose a mood",
        list(playlists.keys())
    )

    st.subheader("Your curated playlist")

    for song in playlists[mood_choice]:
        st.markdown(
            f"<div class='card'>{song}</div>",
            unsafe_allow_html=True
        )

    st.caption("Search these tracks on your preferred music platform.")


st.sidebar.caption("A little space for your feelings.")

elif st.session_state.page == "Activities":

    st.title("Your Personal Activity Corner")
    st.write("Small activities to help you pause, reset and recharge.")

    activities = {
        "Happy": [
            "Create a happy moments playlist.",
            "Write down three things you're grateful for.",
            "Try a creative hobby.",
            "Share something positive with a friend.",
            "Take photographs of things you love."
        ],
        "Sad": [
            "Write your feelings in a journal.",
            "Listen to comforting music.",
            "Read a few pages of your favourite book.",
            "Spend time with someone you trust.",
            "Watch a comforting film."
        ],
        "Anxious": [
            "Try a gentle breathing exercise.",
            "Write down what's worrying you.",
            "Take a quiet five-minute break.",
            "Organise your study space.",
            "Listen to calming instrumental music."
        ],
        "Calm": [
            "Read something interesting.",
            "Try mindful journaling.",
            "Spend some time outdoors.",
            "Make a cup of your favourite drink.",
            "Create a peaceful playlist."
        ],
        "Angry": [
            "Take a break before responding to anything.",
            "Write down what upset you.",
            "Listen to music.",
            "Try a creative activity.",
            "Talk to someone you trust."
        ],
        "Frustrated": [
            "Take a short break from your task.",
            "Divide a difficult task into smaller steps.",
            "Try drawing or doodling.",
            "Write down what you can control.",
            "Return to your task with a fresh perspective."
        ],
        "Overwhelmed": [
            "Make a simple priority list.",
            "Choose just one task to begin.",
            "Clear your study desk.",
            "Take a screen break.",
            "Spend five minutes in a quiet space."
        ],
        "Excited": [
            "Start a new creative project.",
            "Make a list of things you're looking forward to.",
            "Learn something new.",
            "Create a fun playlist.",
            "Share your excitement with a friend."
        ],
        "Bored": [
            "Try a new creative hobby.",
            "Solve a puzzle.",
            "Explore a new topic.",
            "Make a mood board.",
            "Rearrange your study space."
        ],
        "Lonely": [
            "Message someone you trust.",
            "Write a letter to yourself.",
            "Spend time with family.",
            "Try a hobby you enjoy.",
            "Read something comforting."
        ],
        "Motivated": [
            "Set three achievable goals.",
            "Create a study timetable.",
            "Start a new learning project.",
            "Organise your notes.",
            "Celebrate a small accomplishment."
        ],
        "Tired": [
            "Take a break from screens.",
            "Listen to relaxing music.",
            "Read something light.",
            "Have some water.",
            "Give yourself time to rest."
        ],
        "Confused": [
            "Write down your thoughts.",
            "Break a problem into smaller parts.",
            "Talk through your thoughts with someone.",
            "Make a simple pros and cons list.",
            "Take a pause before making a decision."
        ],
        "Grateful": [
            "Write a gratitude list.",
            "Thank someone who helped you.",
            "Capture a favourite moment.",
            "Make a gratitude journal page.",
            "Reflect on something positive today."
        ],
        "Stressed": [
            "Make a realistic task list.",
            "Try a short breathing exercise.",
            "Take a quiet break.",
            "Listen to calming music.",
            "Talk to someone you trust."
        ]
    }

    activity_mood = st.selectbox(
        "How are you feeling?",
        list(activities.keys())
    )

    st.subheader("Suggested activities")

    for number, activity in enumerate(
        activities[activity_mood], start=1
    ):
        st.markdown(
            f"<div class='card'>{number}. {activity}</div>",
            unsafe_allow_html=True
        )


elif st.session_state.page == "Mood Journal":

    st.title("Your Personal Mood Journal")
    st.write("A private space to put your thoughts into words.")

    journal_text = st.text_area(
        "What's on your mind today?",
        height=180,
        placeholder="Start writing here..."
    )

    if st.button("Save journal entry"):
        if journal_text.strip():
            st.session_state.journal.append({
                "date": datetime.now().strftime("%d %b %Y, %I:%M %p"),
                "text": journal_text
            })
            st.success("Your journal entry has been saved.")
        else:
            st.warning("Please write something before saving.")

    st.markdown("---")
    st.subheader("Previous entries")

    if st.session_state.journal:
        for entry in reversed(st.session_state.journal):
            with st.expander(entry["date"]):
                st.write(entry["text"])
    else:
        st.info("Your journal entries will appear here.")

st.markdown("---")

st.markdown("""
<div style="text-align:center; padding:20px;">
    <h3>MOODI</h3>
    <p>Your feelings matter. Take a moment for yourself.</p>
    <p style="font-size:12px;">
        A student wellness demonstration project.
        Not a diagnostic tool.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

st.markdown("""
<div style="text-align:center; padding:20px;">
    <h3>MOODI</h3>
    <p>Your feelings matter. Take a moment for yourself.</p>
    <p style="font-size:12px;">
        A student wellness demonstration project.
        Not a diagnostic tool.
    </p>
</div>
""", unsafe_allow_html=True)
