import requests
import json

def check_gemma_status(model_name="gemma4:e4b"):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model_name,
        "prompt": "Respond with the word 'Operational' if you can read this.",
        "stream": False
    }

    try:
        print(f"--- Testing {model_name} ---")
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {result['response'].strip()}")
            print(f"Status: Model is working properly.")
        else:
            print(f"Error: Server returned status code {response.status_code}")
            print(f"Details: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to Ollama. Is the Ollama app running?")

if __name__ == "__main__":
    check_gemma_status()