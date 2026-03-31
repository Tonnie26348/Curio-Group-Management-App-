import google.generativeai as genai
from django.conf import settings
import os

# Set the key manually for this diagnostic script
os.environ["GOOGLE_API_KEY"] = "AIzaSyCPLdY-JeQAOzycNNeBlVDw7LXdK6e96f0"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

def list_supported_models():
    print("Listing supported models for your API key...")
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"Model Name: {m.name}")
                print(f"Display Name: {m.display_name}")
                print("-" * 20)
    except Exception as e:
        print(f"Error listing models: {e}")

if __name__ == "__main__":
    list_supported_models()
