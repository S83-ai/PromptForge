# utils.py

import streamlit as st
from datetime import datetime


def init_session_history():
    """Initializes session history list if it doesn't exist yet."""
    if "history" not in st.session_state:
        st.session_state.history = []


def add_to_history(result: dict):
    """Adds a completed optimization result to session history."""
    init_session_history()
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "category": result.get("category", "Unknown"),
        "original_prompt": result.get("original_prompt", ""),
        "improved_prompt": result.get("improved_prompt", ""),
        "original_score": result.get("original_score", 0),
        "improved_score": result.get("improved_score", 0),
    }
    st.session_state.history.insert(0, entry)  # newest first


def get_history():
    """Returns the current session history list."""
    init_session_history()
    return st.session_state.history


def clear_history():
    """Clears session history."""
    st.session_state.history = []


def local_quality_score(prompt: str) -> int:
    """
    Simple local heuristic scoring (1-10), independent of Gemini's score.
    Useful as a fallback or sanity check.
    Based on: length, specificity keywords, structure indicators.
    """
    score = 1
    length = len(prompt.split())

    # Length signal
    if length > 40:
        score += 3
    elif length > 15:
        score += 2
    elif length > 5:
        score += 1

    # Specificity keywords
    specificity_keywords = [
        "format", "tone", "length", "words", "perspective",
        "audience", "style", "structure", "example", "step"
    ]
    matches = sum(1 for kw in specificity_keywords if kw in prompt.lower())
    score += min(matches, 4)

    # Structure indicators (numbered lists, colons, etc.)
    if any(char in prompt for char in [":", "-", "1.", "•"]):
        score += 1

    return min(score, 10)