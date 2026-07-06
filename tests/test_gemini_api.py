import os
from dotenv import load_dotenv
from google import genai

# Load .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

print("🔍 Checking environment...")
print("KEY LOADED:", "YES" if API_KEY else "NO")
print("KEY PREFIX:", API_KEY[:8] + "..." if API_KEY else "None")
print("MODEL:", MODEL)

if not API_KEY or API_KEY == "your_gemini_api_key_here":
    raise ValueError("❌ GEMINI_API_KEY is missing or still set to the placeholder value.")

if not MODEL:
    raise ValueError("❌ GEMINI_MODEL not found in .env")

print("\n🚀 Creating Gemini client...")

client = genai.Client(api_key=API_KEY)

print("📡 Sending test request to Gemini...\n")

try:
    response = client.models.generate_content(
        model=MODEL,
        contents="Say hello in one short sentence."
    )

    print("✅ SUCCESS!")
    print("🤖 Gemini Response:")
    print(response.text)

except Exception as e:
    print("❌ ERROR OCCURRED:")
    print(e)