import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ No API key found. Check your .env file has GEMINI_API_KEY=your_key")
    exit()

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Say hello in one short sentence."
    )
    print("✅ Connection successful!")
    print("Gemini says:", response.text)
except Exception as e:
    print("❌ Something went wrong:")
    print(e)