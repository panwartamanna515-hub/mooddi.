
import streamlit as st
from datetime import datetime

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="MOODI | Your Personal Mood Companion",
    page_icon="🌙",
    layout="centered"
)

# ---------------- PINK THEME ----------------

st.markdown("""
<style>

.stApp {
    background: #fff5f8;
    color: #171217;
}

.block-container {
    max-width: 760px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label, span {
    color: #171217 !important;
}

h1 {
    font-size: 42px !important;
    font-weight: 800 !important;
}

h2 {
    font-weight: 700 !important;
}

.stButton button {
    background: #e88bab;
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px;
    font-weight: 600;
    width: 100%;
}

.stButton button:hover {
    background: #d96e95;
    border: none;
}

.stTextArea textarea,
.stTextInput input {
    background: white;
    color: #171217;
    border-radius: 12px;
    border: 1px solid #edc3d2;
}

div[data-baseweb="select"] {
    background: white;
    border-radius: 10px;
}

.card {
    background: white;
    border: 1px solid #f0d5df;
    border-radius: 17px;
    padding: 20px;
    margin: 12px 0;
}

.small-text {
    color: #715b65;
    font-size: 14px;
}

hr {
    border-color: #f0d5df;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION DATA ----------------

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "mood" not in st.session_state:
    st.session_state.mood = "Happy"

if "thoughts" not in st.session_state:
    st.session_state.thoughts = ""

if "history" not in st.session_state:
    st.session_state.history = []


def navigate(page):
    st.session_state.page = page


# ---------------- MOOD INFORMATION ----------------

mood_data = {

    "Happy": {
        "message": "Enjoy this moment and appreciate the little things.",
        "activities": [
            "Write down three things you appreciate.",
            "Try a creative hobby.",
            "Share a positive moment with someone.",
            "Make a list of things you want to achieve."
        ],
        "music": [
            "Happy - Pharrell Williams",
            "Good Life - OneRepublic",
            "Count on Me - Bruno Mars",
            "Walking on Sunshine - Katrina and the Waves"
        ]
    },

    "Sad": {
        "message": "Give yourself permission to have a difficult day. You do not have to figure everything out immediately.",
        "activities": [
            "Write your thoughts in your journal.",
            "Listen to comforting music.",
            "Read something you enjoy.",
            "Spend some quiet time doing something familiar."
        ],
        "music": [
            "Fix You - Coldplay",
            "Photograph - Ed Sheeran",
            "The Night We Met - Lord Huron",
            "Yellow - Coldplay"
        ]
    },

    "Anxious": {
        "message": "Pause for a moment. Focus on what is happening right now rather than everything at once.",
        "activities": [
            "Try a gentle breathing exercise.",
            "Name five things you can see around you.",
            "Write down what is on your mind.",
            "Take a short break from screens."
        ],
        "music": [
            "Weightless - Marconi Union",
            "Sunset Lover - Petit Biscuit",
            "River Flows in You - Yiruma",
            "Bloom - The Paper Kites"
        ]
    },

    "Neutral": {
        "message": "Not every day needs to be extraordinary. It is okay to simply exist and take things at your own pace.",
        "activities": [
            "Read a few pages of a book.",
            "Explore a new interest.",
            "Organise your workspace.",
            "Spend time outdoors."
        ],
        "music": [
            "Sunflower - Post Malone",
            "Riptide - Vance Joy",
            "Perfect - Ed Sheeran",
            "Yellow - Coldplay"
        ]
    },

    "Angry": {
        "message": "Give yourself some space before reacting. Your feelings deserve attention.",
        "activities": [
            "Write down what is bothering you.",
            "Take a quiet break.",
            "Try some gentle stretching.",
            "Listen to calming instrumental music."
        ],
        "music": [
            "Experience - Ludovico Einaudi",
            "Nuvole Bianche - Ludovico Einaudi",
            "Holocene - Bon Iver",
            "Saturn - Sleeping At Last"
        ]
    },

    "Frustrated": {
        "message": "You do not need to solve everything at once. Start with one manageable thing.",
        "activities": [
            "Break a difficult task into smaller steps.",
            "Draw or doodle for a few minutes.",
            "Take a short screen break.",
            "Write down one thing you can control."
        ],
        "music": [
            "The Nights - Avicii",
            "A Sky Full of Stars - Coldplay",
            "Unwritten - Natasha Bedingfield",
            "Good Life - OneRepublic"
        ]
    },

    "Overwhelmed": {
        "message": "Take things one step at a time. You are allowed to pause and reorganise your thoughts.",
        "activities": [
            "Make a list of your current priorities.",
            "Choose one small task to complete.",
            "Spend five minutes in a quiet space.",
            "Put away unnecessary distractions."
        ],
        "music": [
            "Comptine d'un autre été - Yann Tiersen",
            "River Flows in You - Yiruma",
            "Bloom - The Paper Kites",
            "Weightless - Marconi Union"
        ]
    },

    "Excited": {
        "message": "Use this positive energy to explore something you enjoy.",
        "activities": [
            "Create a vision board.",
            "Start a new creative project.",
            "Write down your upcoming goals.",
            "Learn something you have always wanted to try."
        ],
        "music": [
            "On Top of the World - Imagine Dragons",
            "Firework - Katy Perry",
            "Best Day of My Life - American Authors",
            "The Nights - Avicii"
        ]
    },

    "Calm": {
        "message": "Enjoy this peaceful moment. Give yourself time to recharge.",
        "activities": [
            "Read a book.",
            "Try a short meditation.",
            "Write a journal entry.",
            "Enjoy some quiet time."
        ],
        "music": [
            "Clair de Lune - Debussy",
            "River Flows in You - Yiruma",
            "Bloom - The Paper Kites",
            "Nuvole Bianche - Ludovico Einaudi"
        ]
    },

    "Bored": {
        "message": "A little change of routine might help you discover something interesting.",
        "activities": [
            "Solve a puzzle.",
            "Try a new recipe with an adult.",
            "Learn a new skill.",
            "Make a playlist.",
            "Try a creative writing exercise."
        ],
        "music": [
            "Adventure of a Lifetime - Coldplay",
            "Levitating - Dua Lipa",
            "Good Time - Owl City and Carly Rae Jepsen",
            "Golden - Harry Styles"
        ]
    }
}


# ---------------- HEADER ----------------

st.markdown(
    "<h1 style='text-align:center;'>MOODI 🌙</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>Your Personal Mood Companion</p>",
    unsafe_allow_html=True
)

st.divider()


# ---------------- NAVIGATION ----------------

pages = [
    "Home",
    "Mood Check-in",
    "Mood Insights",
    "Music",
    "Activities",
    "Mood Journal"
]

selected_page = st.selectbox(
    "Navigate through MOODI",
    pages,
    index=pages.index(st.session_state.page)
)

st.session_state.page = selected_page

st.divider()


# ---------------- HOME SCREEN ----------------

if st.session_state.page == "Home":

    st.markdown(
        "<h2>Welcome to MOODI</h2>",
        unsafe_allow_html=True
    )

    st.write(
        "A personal space to understand your feelings, "
        "explore your mood and discover activities "
        "that support your everyday well-being."
    )

    st.markdown("""
    <div class="card">
        <h3>Your feelings matter.</h3>
        <p>Take a moment for yourself. Check in with your
        emotions and explore what might help you today.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Explore MOODI")

    if st.button("Start Mood Check-in"):
        navigate("Mood Check-in")
        st.rerun()

    if st.button("Explore Music"):
        navigate("Music")
        st.rerun()

    if st.button("Discover Activities"):
        navigate("Activities")
        st.rerun()

    if st.button("Open Mood Journal"):
        navigate("Mood Journal")
        st.rerun()


# ---------------- MOOD CHECK-IN ----------------

elif st.session_state.page == "Mood Check-in":

    st.header("Mood Check-in")

    st.write(
        "How are you feeling right now? "
        "Choose the option that best describes your mood."
    )

    mood = st.selectbox(
        "Select your current mood",
        list(mood_data.keys())
    )

    thoughts = st.text_area(
        "Would you like to share more?",
        placeholder="Write a little about how you are feeling..."
    )

    if st.button("Save My Mood"):

        st.session_state.mood = mood
        st.session_state.thoughts = thoughts

        st.session_state.history.append({
            "date": datetime.now().strftime("%d %b %Y, %I:%M %p"),
            "mood": mood,
            "thoughts": thoughts
        })

        navigate("Mood Insights")
        st.rerun()


# ---------------- MOOD INSIGHTS ----------------

elif st.session_state.page == "Mood Insights":

    st.header("Your Mood Insights")

    mood = st.session_state.mood
    information = mood_data[mood]

    st.markdown("""
<div style="text-align:center;padding:15px;">
    <h3>MOODI</h3>
    <p style="color:#986777;">
    Your feelings matter. Take a moment for yourself.
    </p>
    <p style="font-size:12px;color:#986777;">
    MOODI is a student demonstration prototype,
    not a diagnostic tool.
    </p>
</div>
""", unsafe_allow_html=True)
