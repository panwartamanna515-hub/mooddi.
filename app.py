
import streamlit as st
from datetime import datetime
from collections import Counter

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="MOODI | Your Personal Mood Companion",
    page_icon="🌙",
    layout="wide"
)

# ---------------- DESIGN ----------------


st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #FFF7FA;
    color: #493943;
}

/* Headings and text */
h1, h2, h3, h4, p, label {
    color: #493943 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #FCEBF1;
}

/* Sidebar text */
[data-testid="stSidebar"] p {
    color: #66515C !important;
}

/* Buttons */
.stButton button {
    background-color: #F7DCE7 !important;
    color: #66515C !important;
    border: 1px solid #F0CEDB !important;
    border-radius: 14px;
}

.stButton button:hover {
    background-color: #FBEAF0 !important;
    color: #66515C !important;
    border-color: #EBC6D5 !important;
}

/* Cards */
.card {
    background-color: #FFFCFD !important;
    color: #66515C !important;
    border: 1px solid #F5E1E9 !important;
    padding: 20px;
    border-radius: 16px;
    margin-bottom: 12px;
}

/* Dividers */
hr {
    border-color: #F5DFE8 !important;
}

/* Success, information and warning boxes */
[data-testid="stAlert"] {
    background-color: #FFF0F5 !important;
    border: 1px solid #F5DCE6 !important;
    color: #66515C !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #66515C !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background-color: #FFFDFE !important;
    border: 1px solid #F4DFE8 !important;
    border-radius: 14px;
    padding: 15px;
}

[data-testid="stMetric"] label,
[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #66515C !important;
}

/* Dropdowns */
[data-baseweb="select"] > div {
    background-color: #FFFCFD !important;
    border-color: #F0D8E2 !important;
    color: #66515C !important;
}

/* Text boxes */
textarea, input {
    background-color: #FFFCFD !important;
    color: #66515C !important;
    border-color: #F0D8E2 !important;
}

/* Progress bars */
[data-testid="stProgressBar"] > div {
    background-color: #F9E8EF !important;
}

[data-testid="stProgressBar"] > div > div {
    background-color: #EBC6D6 !important;
}

/* Radio buttons and selection indicators */
[data-baseweb="radio"] div {
    border-color: #E8C5D4 !important;
}

[data-baseweb="radio"] input:checked + div {
    background-color: #EBC6D6 !important;
}

/* Expandable sections */
[data-testid="stExpander"] {
    background-color: #FFFCFD !important;
    border: 1px solid #F3DFE7 !important;
    border-radius: 14px;
}

/* Links */
a {
    color: #B9879E !important;
}

/* Footer */
.small-text {
    color: #B99BA9 !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- MOOD DATA ----------------

moods = [
    "Happy", "Sad", "Anxious", "Calm", "Angry",
    "Frustrated", "Overwhelmed", "Excited", "Bored",
    "Lonely", "Motivated", "Tired", "Confused",
    "Grateful", "Stressed"
]

mood_messages = {
    "Happy": "Enjoy this moment. Give yourself permission to feel good.",
    "Sad": "You do not have to force yourself to feel better immediately.",
    "Anxious": "Take things one step at a time. You can pause whenever you need.",
    "Calm": "Enjoy this peaceful moment and make some space for yourself.",
    "Angry": "Give yourself some time and space before reacting.",
    "Frustrated": "You can take a break and approach things differently.",
    "Overwhelmed": "You do not have to do everything at once.",
    "Excited": "Use your energy to explore something you enjoy.",
    "Bored": "A small change in your routine might make today interesting.",
    "Lonely": "Connection matters. Consider reaching out to someone you trust.",
    "Motivated": "Use your motivation to take one manageable step.",
    "Tired": "Rest is important. Give yourself some time to recharge.",
    "Confused": "It is okay not to have all the answers right now.",
    "Grateful": "Take a moment to appreciate the little things.",
    "Stressed": "Slow down, prioritise and focus on one thing at a time."
}


# ---------------- MUSIC LIBRARY ----------------

music = {
    "Happy": [
        "Happy - Pharrell Williams",
        "Walking on Sunshine - Katrina and the Waves",
        "Count on Me - Bruno Mars",
        "Good Life - OneRepublic",
        "Sunday Best - Surfaces"
    ],
    "Sad": [
        "The Night We Met - Lord Huron",
        "Fix You - Coldplay",
        "Someone To Stay - Vancouver Sleep Clinic",
        "Yellow - Coldplay",
        "Vienna - Billy Joel"
    ],
    "Anxious": [
        "Weightless - Marconi Union",
        "Bloom - The Paper Kites",
        "Sunset Lover - Petit Biscuit",
        "Clair de Lune - Debussy",
        "River Flows in You - Yiruma"
    ],
    "Calm": [
        "Experience - Ludovico Einaudi",
        "A Walk - Tycho",
        "Nuvole Bianche - Ludovico Einaudi",
        "Comptine d'un autre été - Yann Tiersen",
        "Holocene - Bon Iver"
    ],
    "Angry": [
        "Unstoppable - Sia",
        "Believer - Imagine Dragons",
        "Brave - Sara Bareilles",
        "Dog Days Are Over - Florence + The Machine",
        "Roar - Katy Perry"
    ],
    "Frustrated": [
        "The Climb - Miley Cyrus",
        "Good Life - OneRepublic",
        "Shake It Out - Florence + The Machine",
        "Keep Your Head Up - Andy Grammer",
        "Hall of Fame - The Script"
    ],
    "Overwhelmed": [
        "Sparks - Coldplay",
        "Holocene - Bon Iver",
        "Bloom - The Paper Kites",
        "Yellow - Coldplay",
        "To Build a Home - The Cinematic Orchestra"
    ],
    "Excited": [
        "Levitating - Dua Lipa",
        "Firework - Katy Perry",
        "The Nights - Avicii",
        "Can't Stop the Feeling! - Justin Timberlake",
        "Adventure of a Lifetime - Coldplay"
    ],
    "Bored": [
        "As It Was - Harry Styles",
        "Dance The Night - Dua Lipa",
        "Electric Love - BØRNS",
        "Watermelon Sugar - Harry Styles",
        "Shut Up and Dance - WALK THE MOON"
    ],
    "Lonely": [
        "Count on Me - Bruno Mars",
        "You've Got a Friend - Carole King",
        "Rivers and Roads - The Head and the Heart",
        "Photograph - Ed Sheeran",
        "Somewhere Only We Know - Keane"
    ],
    "Motivated": [
        "Hall of Fame - The Script",
        "The Nights - Avicii",
        "On Top of the World - Imagine Dragons",
        "Unstoppable - Sia",
        "Good Life - OneRepublic"
    ],
    "Tired": [
        "Banana Pancakes - Jack Johnson",
        "Sunset Lover - Petit Biscuit",
        "Yellow - Coldplay",
        "Better Together - Jack Johnson",
        "Bloom - The Paper Kites"
    ],
    "Confused": [
        "Vienna - Billy Joel",
        "Rivers and Roads - The Head and the Heart",
        "Holocene - Bon Iver",
        "The Scientist - Coldplay",
        "Landslide - Fleetwood Mac"
    ],
    "Grateful": [
        "What a Wonderful World - Louis Armstrong",
        "Three Little Birds - Bob Marley",
        "Beautiful Day - U2",
        "Count on Me - Bruno Mars",
        "Put Your Records On - Corinne Bailey Rae"
    ],
    "Stressed": [
        "Weightless - Marconi Union",
        "Clair de Lune - Debussy",
        "Bloom - The Paper Kites",
        "River Flows in You - Yiruma",
        "Sunset Lover - Petit Biscuit"
    ]
}


# ---------------- ACTIVITY LIBRARY ----------------

activities = {
    "Happy": [
        "Create a playlist of your favourite songs.",
        "Make a happy memories scrapbook.",
        "Try a new creative hobby.",
        "Write down three things you appreciate.",
        "Take photographs of things you enjoy.",
        "Share a positive moment with a friend."
    ],
    "Sad": [
        "Write down what you are feeling.",
        "Read a comforting book.",
        "Listen to your favourite music.",
        "Spend some time with someone you trust.",
        "Watch a familiar comfort film.",
        "Write a kind letter to yourself."
    ],
    "Anxious": [
        "Try slow, comfortable breathing.",
        "Write down your thoughts.",
        "Take a quiet screen break.",
        "Organise your study desk.",
        "Listen to instrumental music.",
        "Focus on one small task."
    ],
    "Calm": [
        "Read a few pages of a book.",
        "Try mindful journaling.",
        "Spend some time outdoors.",
        "Make a peaceful playlist.",
        "Try a simple drawing activity.",
        "Plan something you are looking forward to."
    ],
    "Angry": [
        "Pause before responding to a situation.",
        "Write down what upset you.",
        "Take some quiet time.",
        "Try drawing or doodling.",
        "Talk to someone you trust.",
        "Listen to music that helps you unwind."
    ],
    "Frustrated": [
        "Take a short break from your task.",
        "Divide a difficult task into smaller steps.",
        "Try a creative activity.",
        "Write down what you can control.",
        "Organise your notes.",
        "Return to your task with a fresh perspective."
    ],
    "Overwhelmed": [
        "Create a simple priority list.",
        "Choose one task to begin.",
        "Clear your study desk.",
        "Take a screen break.",
        "Write down everything on your mind.",
        "Give yourself permission to pause."
    ],
    "Excited": [
        "Start a new creative project.",
        "Make a list of things you look forward to.",
        "Learn something new.",
        "Create a fun playlist.",
        "Make a personal inspiration board.",
        "Share your excitement with a friend."
    ],
    "Bored": [
        "Solve a puzzle.",
        "Explore a new subject.",
        "Make a mood board.",
        "Try a new recipe with family.",
        "Rearrange your study space.",
        "Start a small art project."
    ],
    "Lonely": [
        "Message someone you trust.",
        "Spend time with family.",
        "Write a letter to yourself.",
        "Try a hobby you enjoy.",
        "Read something comforting.",
        "Plan a simple activity with a friend."
    ],
    "Motivated": [
        "Set three realistic goals.",
        "Create a study timetable.",
        "Start a learning project.",
        "Organise your notes.",
        "Complete one pending task.",
        "Write down your achievements."
    ],
    "Tired": [
        "Take a break from screens.",
        "Listen to relaxing music.",
        "Read something light.",
        "Drink some water.",
        "Give yourself time to rest.",
        "Choose a manageable task instead of overloading yourself."
    ],
    "Confused": [
        "Write down your thoughts.",
        "Break a problem into smaller parts.",
        "Talk through your thoughts with someone.",
        "Make a simple pros and cons list.",
        "Ask for help with a difficult topic.",
        "Take a pause before making a decision."
    ],
    "Grateful": [
        "Write a gratitude list.",
        "Thank someone who helped you.",
        "Capture a favourite moment.",
        "Make a gratitude journal page.",
        "Reflect on something positive today.",
        "Create a collection of happy memories."
    ],
    "Stressed": [
        "Make a realistic task list.",
        "Try comfortable, slow breathing.",
        "Take a quiet break.",
        "Listen to calming music.",
        "Talk to someone you trust.",
        "Break your schoolwork into smaller tasks."
    ]
}


# ---------------- SESSION DATA ----------------

if "history" not in st.session_state:
    st.session_state.history = []

if "journal" not in st.session_state:
    st.session_state.journal = []

if "current_mood" not in st.session_state:
    st.session_state.current_mood = ""


# ---------------- NAVIGATION ----------------

st.sidebar.markdown("# MOODI 🌙")
st.sidebar.caption("YOUR PERSONAL MOOD COMPANION")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "EXPLORE",
    [
        "Home",
        "Mood Check-in",
        "Mood Insights",
        "Music",
        "Activities",
        "Mood Journal"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("A little space for your feelings.")


# ---------------- HOME ----------------

if page == "Home":

    st.title("MOODI 🌙")
    st.subheader("Your Personal Mood Companion")

    st.markdown("""
    <div class="card">
        <h2>A little pause, just for you.</h2>
        <p>Understand your feelings, explore activities,
        discover music and make time for yourself.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("### Welcome to your personal space.")

    st.info(
        "You do not have to have everything figured out today."
    )

    if st.session_state.current_mood:
        st.markdown("### Your latest check-in")
        st.success(
            "Your selected mood: " +
            st.session_state.current_mood
        )
    else:
        st.write("You have not completed a mood check-in yet.")

    st.markdown("### Explore MOODI")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
        <h3>Mood Check-in</h3>
        <p>Pause and identify how you feel.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
        <h3>Music Library</h3>
        <p>Find music suggestions for different moods.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
        <h3>Activities</h3>
        <p>Explore small activities for your day.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
        <h3>Mood Journal</h3>
        <p>Give your thoughts a place to belong.</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- MOOD CHECK-IN ----------------

elif page == "Mood Check-in":

    st.title("How are you feeling today?")
    st.write("Choose the mood that best describes how you feel.")

    selected_mood = st.selectbox(
        "Select your mood",
        moods
    )

    feeling = st.text_area(
        "Would you like to describe your feelings?",
        placeholder="Write anything on your mind..."
    )

    if st.button("Save my mood"):

        today = datetime.now().strftime("%d %b %Y")

        st.session_state.current_mood = selected_mood

        st.session_state.history.append({
            "mood": selected_mood,
            "date": today,
            "feeling": feeling
        })

        st.success("Your mood has been saved.")

        st.markdown("### A little reminder")

        st.info(mood_messages[selected_mood])

        st.write(
            "You can now explore your music and activity suggestions."
        )


# ---------------- MOOD INSIGHTS ----------------

elif page == "Mood Insights":

    st.title("Your Mood Insights")
    st.write("A space to reflect on your emotional patterns.")

    if len(st.session_state.history) > 0:

        st.metric(
            "Total mood check-ins",
            len(st.session_state.history)
        )

        latest = st.session_state.history[-1]

        st.markdown("### Your latest mood")

        st.success(latest["mood"])
        st.caption("Recorded on " + latest["date"])

        st.markdown("### Your mood history")

        mood_counts = Counter(
            item["mood"] for item in st.session_state.history
        )

        st.markdown("### Mood check-in summary")

        for mood, count in mood_counts.items():
            st.write(mood)
            st.progress(
                count / len(st.session_state.history)
            )

        for item in reversed(st.session_state.history):
            with st.expander(
                item["mood"] + " | " + item["date"]
            ):
                if item["feeling"]:
                    st.write(item["feeling"])
                else:
                    st.write("No additional note was added.")

    else:
        st.info(
            "Complete your first mood check-in to see your insights."
        )


# ---------------- MUSIC ----------------

elif page == "Music":

    st.title("Your Mood, Your Music")
    st.write("A curated music corner for different feelings.")

    music_mood = st.selectbox(
        "Choose a mood",
        moods
    )

    st.markdown("### Your curated playlist")

    for number, song in enumerate(
        music[music_mood], start=1
    ):
        st.markdown(
            "<div class='card'><b>" +
            str(number) + ". " + song +
            "</b></div>",
            unsafe_allow_html=True
        )

    st.caption(
        "Search these tracks on your preferred music platform."
    )


# ---------------- ACTIVITIES ----------------

elif page == "Activities":

    st.title("Your Personal Activity Corner")
    st.write(
        "Small activities to help you pause, reset and recharge."
    )

    activity_mood = st.selectbox(
        "How are you feeling?",
        moods
    )

    st.markdown("### Suggested activities")

    for number, activity in enumerate(
        activities[activity_mood], start=1
    ):
        st.markdown(
            "<div class='card'>" +
            str(number) + ". " + activity +
            "</div>",
            unsafe_allow_html=True
        )

    st.markdown("### Student study reset")

    study_tips = [
        "Clear your study desk.",
        "Choose one subject to focus on.",
        "Break your work into smaller tasks.",
        "Keep your study materials organised.",
        "Take reasonable breaks between study sessions."
    ]

    for tip in study_tips:
        st.write("- " + tip)


# ---------------- MOOD JOURNAL ----------------

elif page == "Mood Journal":

    st.title("Your Personal Mood Journal")

    st.write(
        "A private space to put your thoughts into words."
    )

    journal_text = st.text_area(
        "What's on your mind today?",
        height=180,
        placeholder="Start writing here..."
    )

    if st.button("Save journal entry"):

        if journal_text.strip():

            st.session_state.journal.append({
                "date": datetime.now().strftime(
                    "%d %b %Y, %I:%M %p"
                ),
                "text": journal_text
            })

            st.success("Your journal entry has been saved.")

        else:
            st.warning("Please write something before saving.")

    st.markdown("---")
    st.markdown("### Previous entries")

    if st.session_state.journal:

        for entry in reversed(st.session_state.journal):

            with st.expander(entry["date"]):
                st.write(entry["text"])

    else:
        st.info("Your journal entries will appear here.")


# ---------------- FOOTER ----------------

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
