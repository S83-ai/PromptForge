# optimizer.py

import os
import json
import streamlit as st
from dotenv import load_dotenv
from google import genai
from prompts import SYSTEM_PROMPT, build_user_message

load_dotenv()  # reads .env and loads GEMINI_API_KEY into environment (for local dev)

# Try .env first (local), fall back to Streamlit secrets (deployed)
api_key = os.environ.get("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-2.5-flash"


def optimize_prompt(user_prompt: str, category: str) -> dict:
    """
    Sends the user's weak prompt to Gemini and returns a structured dict
    with the improved prompt, explanation, and scores.
    """
    user_message = build_user_message(user_prompt, category)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=user_message,
            config={
                "system_instruction": SYSTEM_PROMPT,
                "temperature": 0.7,
            },
        )

        raw_text = response.text.strip()

        # Safety net in case Gemini wraps output in markdown fences despite instructions
        if raw_text.startswith("```"):
            raw_text = raw_text.strip("`")
            if raw_text.lower().startswith("json"):
                raw_text = raw_text[4:].strip()

        result = json.loads(raw_text)
        return result

    except json.JSONDecodeError:
        return {
            "error": "Failed to parse Gemini response as JSON",
            "raw_response": raw_text
        }
    except Exception as e:
        return {
            "error": str(e)
        }


# Quick standalone test — run: python optimizer.py
if __name__ == "__main__":
    test_prompt = "write me something about dogs"
    test_category = "Creative Writing"

    output = optimize_prompt(test_prompt, test_category)
    print(json.dumps(output, indent=2))