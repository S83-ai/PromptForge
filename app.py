# app.py

import streamlit as st
from optimizer import optimize_prompt
from prompts import CATEGORIES
from utils import add_to_history, get_history, clear_history

st.set_page_config(page_title="PromptForge ✨", page_icon="🧚", layout="wide")

# --- Magical CSS ---
st.markdown("""
<style>
    .stApp {
        background: radial-gradient(circle at 20% 20%, #2d1b4e 0%, #1a0f2e 40%, #0d0618 100%);
    }

    @keyframes twinkle {
        0%, 100% { opacity: 0.3; transform: scale(0.8); }
        50% { opacity: 1; transform: scale(1.2); }
    }

    .sparkle {
        position: fixed;
        color: #FFD700;
        animation: twinkle 2.5s ease-in-out infinite;
        pointer-events: none;
        z-index: 0;
        font-size: 1.2rem;
    }

    .main-header {
        background: linear-gradient(135deg, #FF9DE2 0%, #B968F7 40%, #6EC6FF 100%);
        padding: 2.2rem 2rem;
        border-radius: 24px;
        margin-bottom: 2rem;
        box-shadow: 0 0 40px rgba(185, 104, 247, 0.5), inset 0 0 30px rgba(255,255,255,0.15);
        border: 1px solid rgba(255,255,255,0.3);
        text-align: center;
    }
    .main-header h1 {
        color: white;
        font-size: 2.8rem;
        margin: 0;
        text-shadow: 0 0 20px rgba(255,255,255,0.8), 0 0 40px rgba(255,157,226,0.6);
        letter-spacing: 1px;
    }
    .main-header p {
        color: rgba(255,255,255,0.95);
        font-size: 1.1rem;
        margin-top: 0.5rem;
        font-style: italic;
    }

    .score-card {
        background: linear-gradient(160deg, rgba(45,27,78,0.9), rgba(26,15,46,0.9));
        border-radius: 20px;
        padding: 1.4rem;
        border: 1px solid rgba(255,255,255,0.15);
        box-shadow: 0 0 20px rgba(255,255,255,0.05);
    }
    .original-card {
        border: 1px solid rgba(255,120,150,0.4);
        box-shadow: 0 0 25px rgba(255,120,150,0.25);
    }
    .improved-card {
        border: 1px solid rgba(255,215,0,0.5);
        box-shadow: 0 0 30px rgba(255,215,0,0.35);
    }

    div[data-testid="stMetricValue"] {
        font-size: 2.2rem;
        background: linear-gradient(90deg, #FFD700, #FF9DE2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }

    .stButton button {
        border-radius: 50px;
        font-weight: 700;
        background: linear-gradient(135deg, #B968F7, #FF9DE2);
        color: white;
        border: none;
        box-shadow: 0 0 20px rgba(185,104,247,0.6);
        transition: all 0.2s ease;
    }
    .stButton button:hover {
        box-shadow: 0 0 35px rgba(255,157,226,0.9);
        transform: translateY(-2px);
    }

    div[data-testid="stExpander"] {
        border-radius: 16px;
        border: 1px solid rgba(255,215,0,0.25);
        background: rgba(45,27,78,0.4);
    }

    textarea, .stSelectbox div {
        border-radius: 14px !important;
    }

    h4 {
        color: #FFD700 !important;
        text-shadow: 0 0 10px rgba(255,215,0,0.4);
    }
</style>

<div class="sparkle" style="top:8%; left:5%;">✦</div>
<div class="sparkle" style="top:15%; left:90%; animation-delay:0.5s;">✧</div>
<div class="sparkle" style="top:40%; left:12%; animation-delay:1s;">✦</div>
<div class="sparkle" style="top:65%; left:85%; animation-delay:1.5s;">✧</div>
<div class="sparkle" style="top:80%; left:8%; animation-delay:0.8s;">✦</div>
<div class="sparkle" style="top:25%; left:50%; animation-delay:2s;">✧</div>
""", unsafe_allow_html=True)

st.markdown("""
<style>
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .stApp {
        background: linear-gradient(-45deg, #2d1b4e, #4a2d7a, #6a2d8f, #2d1b6e, #1a0f2e);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }

    @keyframes twinkle {
        0%, 100% { opacity: 0.2; transform: scale(0.7); }
        50% { opacity: 1; transform: scale(1.3); }
    }

    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-15px); }
    }

    .sparkle {
        position: fixed;
        color: #FFD700;
        animation: twinkle 3s ease-in-out infinite, float 6s ease-in-out infinite;
        pointer-events: none;
        z-index: 0;
        font-size: 1.3rem;
    }

    /* Glassmorphism header */
    .main-header {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        padding: 2.2rem 2rem;
        border-radius: 24px;
        margin-bottom: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px rgba(185, 104, 247, 0.3), inset 0 0 30px rgba(255,255,255,0.05);
        text-align: center;
    }
    .main-header h1 {
        color: white;
        font-size: 2.8rem;
        margin: 0;
        text-shadow: 0 0 20px rgba(255,255,255,0.8), 0 0 40px rgba(255,157,226,0.6);
        letter-spacing: 1px;
    }
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1.1rem;
        margin-top: 0.5rem;
        font-style: italic;
    }

    /* Glassmorphism score cards */
    .score-card {
        background: rgba(255, 255, 255, 0.06);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border-radius: 20px;
        padding: 1.4rem;
        border: 1px solid rgba(255, 255, 255, 0.15);
    }
    .original-card {
        border: 1px solid rgba(255,120,150,0.4);
        box-shadow: 0 8px 32px rgba(255,120,150,0.15);
    }
    .improved-card {
        border: 1px solid rgba(255,215,0,0.4);
        box-shadow: 0 8px 32px rgba(255,215,0,0.2);
    }

    div[data-testid="stMetricValue"] {
        font-size: 2.2rem;
        background: linear-gradient(90deg, #FFD700, #FF9DE2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }

    /* Glassy inputs */
    .stTextArea textarea, .stSelectbox div[data-baseweb="select"] {
        background: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px);
        border-radius: 14px !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
    }

    .stButton button {
        border-radius: 50px;
        font-weight: 700;
        background: rgba(185, 104, 247, 0.3);
        backdrop-filter: blur(10px);
        color: white;
        border: 1px solid rgba(255,255,255,0.3);
        box-shadow: 0 0 20px rgba(185,104,247,0.5);
        transition: all 0.2s ease;
    }
    .stButton button:hover {
        box-shadow: 0 0 35px rgba(255,157,226,0.8);
        transform: translateY(-2px);
        background: rgba(255, 157, 226, 0.3);
    }

    div[data-testid="stExpander"] {
        border-radius: 16px;
        border: 1px solid rgba(255,215,0,0.2);
        background: rgba(255, 255, 255, 0.04);
        backdrop-filter: blur(12px);
    }

    /* Sidebar glass */
    section[data-testid="stSidebar"] {
        background: rgba(20, 10, 35, 0.5);
        backdrop-filter: blur(20px);
    }

    h4 {
        color: #FFD700 !important;
        text-shadow: 0 0 10px rgba(255,215,0,0.4);
    }
</style>

<div class="sparkle" style="top:8%; left:5%;">✦</div>
<div class="sparkle" style="top:15%; left:90%; animation-delay:0.5s;">✧</div>
<div class="sparkle" style="top:40%; left:12%; animation-delay:1s;">✦</div>
<div class="sparkle" style="top:65%; left:85%; animation-delay:1.5s;">✧</div>
<div class="sparkle" style="top:80%; left:8%; animation-delay:0.8s;">✦</div>
<div class="sparkle" style="top:25%; left:50%; animation-delay:2s;">✧</div>
<div class="sparkle" style="top:55%; left:30%; animation-delay:1.2s;">✦</div>
<div class="sparkle" style="top:10%; left:65%; animation-delay:2.3s;">✧</div>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("""
<div class="main-header">
    <h1>🧚‍♀️ PromptForge ✨</h1>
    <p>Wave your wand over a weak prompt. Watch it transform. 🪄</p>
</div>
""", unsafe_allow_html=True)

# --- Input section ---
user_prompt = st.text_area("✍️ Your prompt", height=120, placeholder="e.g. write me something about dogs")
category = st.selectbox("🔮 Category", CATEGORIES)

if st.button("🪄 Cast the Spell", type="primary", use_container_width=True):
    if not user_prompt.strip():
        st.warning("The wand needs a prompt to work its magic first ✨")
    else:
        with st.spinner("Sprinkling fairy dust... ✨🧚"):
            result = optimize_prompt(user_prompt, category)

        if "error" in result:
            st.error(f"The spell fizzled: {result['error']}")
            if "raw_response" in result:
                st.code(result["raw_response"])
        else:
            add_to_history(result)
            st.session_state.last_result = result

# --- Show latest result ---
if "last_result" in st.session_state:
    result = st.session_state.last_result
    st.toast("✨ Transformation complete! ✨")

    st.markdown("###")
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown('<div class="score-card original-card">', unsafe_allow_html=True)
        st.markdown("#### 🌑 Before the Spell")
        st.metric("Quality Score", f"{result['original_score']}/10")
        st.code(result["original_prompt"], language=None)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="score-card improved-card">', unsafe_allow_html=True)
        st.markdown("#### ⭐ After the Spell")
        delta = result["improved_score"] - result["original_score"]
        st.metric("Quality Score", f"{result['improved_score']}/10", delta=delta)
        st.code(result["improved_prompt"], language=None)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("###")
    st.markdown("#### 🌟 The Magic Behind It")
    for point in result["explanation"]:
        st.markdown(f"- ✨ {point}")

# --- Sidebar history ---
with st.sidebar:
    st.markdown("## 📖 Spellbook (History)")
    history = get_history()

    if not history:
        st.caption("No spells cast yet. 🌙")
    else:
        if st.button("🗑️ Clear Spellbook", use_container_width=True):
            clear_history()
            st.rerun()

        st.markdown("---")

        for entry in history:
            with st.expander(f"✨ **{entry['category']}**  \n{entry['timestamp']}"):
                st.caption("Before")
                st.code(entry["original_prompt"], language=None)
                st.caption("After")
                st.code(entry["improved_prompt"], language=None)
                st.markdown(f"**Score:** {entry['original_score']} → {entry['improved_score']} ⭐")