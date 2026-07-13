# app.py

import streamlit as st
from optimizer import optimize_prompt
from prompts import CATEGORIES
from utils import add_to_history, get_history, clear_history

st.set_page_config(page_title="PromptForge", page_icon="🛠️", layout="wide")

# --- Custom CSS ---
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #7C3AED 0%, #EC4899 100%);
        padding: 2rem 2rem 1.5rem 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
    }
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        margin: 0;
    }
    .main-header p {
        color: rgba(255,255,255,0.85);
        font-size: 1.05rem;
        margin-top: 0.4rem;
    }
    .score-card {
        background: #1E1E2E;
        border-radius: 12px;
        padding: 1.2rem;
        border: 1px solid #333;
    }
    .original-card {
        border-left: 4px solid #EF4444;
    }
    .improved-card {
        border-left: 4px solid #22C55E;
    }
    div[data-testid="stMetricValue"] {
        font-size: 2rem;
    }
    .stButton button {
        border-radius: 8px;
        font-weight: 600;
    }
    div[data-testid="stExpander"] {
        border-radius: 10px;
        border: 1px solid #333;
    }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("""
<div class="main-header">
    <h1>🛠️ PromptForge</h1>
    <p>Paste a weak prompt. Get back a stronger one.</p>
</div>
""", unsafe_allow_html=True)

# --- Input section ---
user_prompt = st.text_area("Your prompt", height=120, placeholder="e.g. write me something about dogs")
category = st.selectbox("Category", CATEGORIES)

if st.button("✨ Optimize", type="primary", use_container_width=True):
    if not user_prompt.strip():
        st.warning("Please enter a prompt first.")
    else:
        with st.spinner("Optimizing with Gemini..."):
            result = optimize_prompt(user_prompt, category)

        if "error" in result:
            st.error(f"Something went wrong: {result['error']}")
            if "raw_response" in result:
                st.code(result["raw_response"])
        else:
            add_to_history(result)
            st.session_state.last_result = result

# --- Show latest result ---
if "last_result" in st.session_state:
    result = st.session_state.last_result
    st.toast("Optimized! 🎉")

    st.markdown("###")  # spacer
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown('<div class="score-card original-card">', unsafe_allow_html=True)
        st.markdown("#### 🔴 Original")
        st.metric("Quality Score", f"{result['original_score']}/10")
        st.code(result["original_prompt"], language=None)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="score-card improved-card">', unsafe_allow_html=True)
        st.markdown("#### 🟢 Improved")
        delta = result["improved_score"] - result["original_score"]
        st.metric("Quality Score", f"{result['improved_score']}/10", delta=delta)
        st.code(result["improved_prompt"], language=None)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("###")
    st.markdown("#### 💡 What changed")
    for point in result["explanation"]:
        st.markdown(f"- {point}")

# --- Sidebar history ---
with st.sidebar:
    st.markdown("## 📜 History")
    history = get_history()

    if not history:
        st.caption("No history yet.")
    else:
        if st.button("🗑️ Clear History", use_container_width=True):
            clear_history()
            st.rerun()

        st.markdown("---")

        for entry in history:
            with st.expander(f"**{entry['category']}**  \n{entry['timestamp']}"):
                st.caption("Original")
                st.code(entry["original_prompt"], language=None)
                st.caption("Improved")
                st.code(entry["improved_prompt"], language=None)
                st.markdown(f"**Score:** {entry['original_score']} → {entry['improved_score']}")