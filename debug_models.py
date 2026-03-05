import requests
import os
import sys

# Default to localhost:11434
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

def check_ollama():
    print(f"Checking Ollama connection at {OLLAMA_HOST}...")
    try:
        # Check if Ollama is running
        r = requests.get(f"{OLLAMA_HOST}/")
        if r.status_code == 200:
            print("✅ Ollama is running!")
        else:
            print(f"⚠️ Ollama returned status code: {r.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to Ollama. Is it running? (Try 'ollama serve')")
        return

    print("\nListing available local models...")
    try:
        r = requests.get(f"{OLLAMA_HOST}/api/tags")
        if r.status_code == 200:
            models = r.json().get('models', [])
            if not models:
                print("⚠️ No models found. Run 'ollama pull llama3' or similar.")
            for m in models:
                print(f" - {m['name']}")
        else:
            print(f"❌ Error getting tags: {r.text}")
    except Exception as e:
        print(f"❌ Error listing models: {e}")

if __name__ == "__main__":
    check_ollama()
