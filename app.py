# app.py — Video Idea Generator (Streamlit)
import random
import streamlit as st

categories = ["Cinematic", "Music", "Tech", "Lifestyle", "Motivation"]
ideas = {
    "Cinematic": [
        "chasing time through city reflections",
        "a day compressed into 90s told through shadows",
        "a story told entirely through reflections",
    ],
    "Music": [
        "intimate one-instrument session in nature",
        "visual remix of vocals with city ambiences",
        "building a beat from found objects",
    ],
    "Tech": [
        "explaining AI tools visually",
        "gear review as cinematic short",
        "24 hours without phone documented artistically",
    ],
    "Lifestyle": [
        "minimalist morning routine",
        "weekend reset in a continuous take",
        "time-lapse of a creative work session",
    ],
    "Motivation": [
        "from burnout to daily wins",
        "tiny habits that changed my life",
        "7-day creative challenge recap",
    ],
}
moods = ["Dreamy", "Dark", "Happy", "Epic", "Melancholic"]
tones = ["Emotional", "Funny", "Serious", "Inspirational"]
camera_styles = ["Handheld", "Tripod", "Drone", "POV", "Slow Motion"]


def gen_idea(cat=None, mood=None, tone=None, cam=None):
    if cat is None or cat == "Random":
        cat = None
    if mood is None or mood == "Random":
        mood = None
    if tone is None or tone == "Random":
        tone = None
    if cam is None or cam == "Random":
        cam = None

    if cat is None:
        cat = random.choice(categories)
    if mood is None:
        mood = random.choice(moods)
    if tone is None:
        tone = random.choice(tones)
    if cam is None:
        cam = random.choice(camera_styles)

    idea_phrase = random.choice(ideas.get(cat, ["visual experiment"]))
    title = f"{cat} — {idea_phrase.title()}"
    description = f"A {mood.lower()} {tone.lower()} {cat.lower()} short: {idea_phrase} (shot: {cam})."
    creative_direction = f"CAMERA: {cam}\nHOOK: Start with a strong visual contrast\nSTRUCTURE: Hook → Variation → Reveal\nMUSIC: {tone.lower()} style suggestion"
    return {
        "title": title,
        "description": description,
        "creative_direction": creative_direction,
    }


st.set_page_config(page_title="Video Idea Generator", layout="centered")
st.title("🎬 VIDEO IDEA GENERATOR")

with st.sidebar:
    st.header("Options (optional)")
    cat = st.selectbox("Category", ["Random"] + categories, index=0)
    mood = st.selectbox("Mood", ["Random"] + moods, index=0)
    tone = st.selectbox("Tone", ["Random"] + tones, index=0)
    cam = st.selectbox("Camera style", ["Random"] + camera_styles, index=0)
    if st.button("Generate"):
        idea = gen_idea(cat, mood, tone, cam)
        st.session_state["last_idea"] = idea

if "last_idea" not in st.session_state:
    st.session_state["last_idea"] = gen_idea()

idea = st.session_state["last_idea"]
st.subheader(idea["title"])
st.write(idea["description"])
st.markdown("**Creative Direction**")
st.code(idea["creative_direction"])

col1, col2 = st.columns(2)
with col1:
    if st.button("Save idea to file"):
        with open("video_ideas.txt", "a", encoding="utf-8") as f:
            f.write(f"{idea['title']} - {idea['description']}\n")
        st.success("Saved to video_ideas.txt")
with col2:
    st.download_button(
        "Download idea as text",
        data=f"{idea['title']}\n\n{idea['description']}\n\n{idea['creative_direction']}",
        file_name="video_idea.txt",
    )
