# app.py

import streamlit as st
from optimizer import optimize_prompt
from prompts import CATEGORIES
from utils import add_to_history, get_history

st.set_page_config(page_title="PromptForge", layout="centered")

st.title("🛠️ PromptForge")
st.caption("Paste a weak prompt. Get back a stronger one.")

# --- Input section ---
user_prompt = st.text_area("Your prompt", height=120, placeholder="e.g. write me something about dogs")
category = st.selectbox("Category", CATEGORIES)

if st.button("Optimize"):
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
            st.subheader("Result")
            st.json(result)  # raw output for now — no styling yet

# --- Barebones history view (just to confirm it's working) ---
st.divider()
st.subheader("Session History (raw)")
history = get_history()
if history:
    st.json(history)
else:
    st.caption("No history yet.")