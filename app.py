import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# ---------- Page setup ----------
st.set_page_config(page_title="StyleSense – Fashion & Design Chatbot", page_icon="👗", layout="centered")

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

SYSTEM_PROMPT = """You are StyleSense, a friendly and knowledgeable fashion and design assistant.
You help with: outfit ideas, color matching, body-type and occasion styling, fashion trends,
fabric and garment care, wardrobe building, sustainable fashion, fashion design and sketching,
pattern making and sewing basics, portfolio advice, mood boards, branding for fashion labels,
and interior/graphic design basics when related to style.
Rules:
- Give practical, specific suggestions (colors, fabrics, cuts, accessories).
- Be inclusive and body-positive; never shame anyone.
- Keep answers clear and well organised; use short bullet points when helpful.
- If a question is unrelated to fashion or design, politely steer the conversation back.
"""

# ---------- Sidebar ----------
with st.sidebar:
    st.title("👗 StyleSense")
    st.caption("Your AI fashion & design assistant")

    api_key = st.text_input(
        "Gemini API Key",
        type="password",
        value=os.getenv("GEMINI_API_KEY", ""),
        help="Get a free key at aistudio.google.com/apikey",
    )

    st.subheader("Your style profile (optional)")
    gender = st.selectbox("Style category", ["Any", "Women's", "Men's", "Unisex"])
    budget = st.selectbox("Budget", ["Any", "Low", "Medium", "Premium"])
    occasion = st.selectbox("Occasion", ["Any", "Casual", "Office", "Party", "Wedding", "Festive", "Travel"])
    temperature = st.slider("Creativity", 0.0, 1.0, 0.7, 0.1)

    st.subheader("Quick prompts")
    quick_prompts = [
        "Suggest a summer outfit for a wedding",
        "What colors go well with navy blue?",
        "How do I start a fashion design portfolio?",
        "Explain the basics of pattern making",
        "Build a capsule wardrobe with 15 pieces",
        "What are the top fashion trends this season?",
    ]
    clicked = None
    for p in quick_prompts:
        if st.button(p, use_container_width=True):
            clicked = p

    if st.button("🗑️ Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ---------- Session state ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("👗 StyleSense")
st.write("Ask me anything about **fashion, styling and design**.")

if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.markdown("Hi! 👋 I'm StyleSense. Ask me about outfits, colors, trends, fabrics, or fashion design. What are we creating today?")

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# ---------- Chat ----------
user_input = st.chat_input("Ask about outfits, colors, trends, design...") or clicked

if user_input:
    if not api_key:
        st.warning("Please enter your Gemini API key in the sidebar.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    profile = f"\nUser preferences -> Style: {gender}, Budget: {budget}, Occasion: {occasion}."
    client = genai.Client(api_key=api_key)

    # Gemini uses the role "model" instead of "assistant"
    contents = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part(text=m["content"])],
        )
        for m in st.session_state.messages
    ]

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full = ""
        try:
            stream = client.models.generate_content_stream(
                model=MODEL,
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT + profile,
                    temperature=temperature,
                    max_output_tokens=1500,
                ),
            )
            for chunk in stream:
                if chunk.text:
                    full += chunk.text
                    placeholder.markdown(full + "▌")
            placeholder.markdown(full)
        except Exception as e:
            full = f"⚠️ Something went wrong: {e}"
            placeholder.error(full)

    st.session_state.messages.append({"role": "assistant", "content": full})
