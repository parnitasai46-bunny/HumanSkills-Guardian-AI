import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from the .env file
load_dotenv(override=True)

# Initialize the client. The new SDK automatically picks up GEMINI_API_KEY
# from the environment if not passed explicitly, but we can also pass it.
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

print("KEY STATUS:", "FOUND" if api_key else "MISSING")
print("MODEL:", model)

if not api_key or api_key == "your_gemini_api_key_here":
    print("[ERROR] Invalid or missing API key in .env")
    exit()
if not model:
    print("[ERROR] GEMINI_MODEL not set in .env")
    exit()
client = genai.Client(api_key=api_key)

    print(f"\n Sending request to {model}...")
    try:
        response = client.models.generate_content(
            model=model,
            contents="Say hello"
        )
        print("\n Response:\n", response.text)
    except Exception as e:
        print("\n API ERROR:\n", e)
