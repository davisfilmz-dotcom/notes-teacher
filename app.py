import streamlit as st
from google import genai
from PIL import Image

st.title("AI Notes Teacher")
st.write("Upload messy notes or type a topic. Get simple notes, detailed notes, and a quiz.")

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except:
    api_key = st.text_input("Paste your Gemini API key", type="password")
topic = st.text_input("Topic or messy notes (optional)")
uploaded = st.file_uploader("Upload photo of notes", type=["jpg", "jpeg", "png"])

PROMPT = """
You are AI Notes Teacher, built for African students.
Turn the notes/photo/topic into:
TITLE
SIMPLE VERSION: explain like I am new, with a real-life example.
DETAILED NOTES: clean professional notes with headings.
KEY WORDS: 5 words defined in one line each.
QUIZ: 5 questions easy to hard, no answers yet.
If notes are wrong, correct them gently.
"""

if st.button("Teach Me"):
    if not api_key:
        st.error("Paste your API key first")
    elif not topic and not uploaded:
        st.error("Add a topic or upload a photo")
    else:
        client = genai.Client(api_key=api_key)
        contents = [PROMPT + "\nTopic/notes: " + topic]
        if uploaded:
            contents.append(Image.open(uploaded))
        with st.spinner("Building your notes..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=contents
            )
        st.markdown(response.text)