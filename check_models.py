import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv(override=True)
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

print("Listing available models...")
try:
    print("calling genai.list_models()...")
    for m in genai.list_models():
        print(f"Found: {m.name}")
        print(f" - Methods: {m.supported_generation_methods}")
except Exception as e:
    print(f"Error: {e}")
