import os
import json
import requests
from typing import Optional

# Load Gemini API key from environment (user must set GITHUB_TOKEN or GEMINI_API_KEY)
API_KEY = os.getenv("GEMINI_API_KEY")
API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"

def call_llm(prompt: str) -> str:
    """Call the Gemini LLM API with the given prompt.
    Returns the generated text response.
    If no API key is set, falls back to a simple echo placeholder.
    """
    if not API_KEY:
        # Placeholder behavior when no API key is configured
        return f"[Placeholder LLM] {prompt}"
    try:
        payload = {
            "contents": [
                {"role": "user", "parts": [{"text": prompt}]}
            ]
        }
        params = {"key": API_KEY}
        headers = {"Content-Type": "application/json"}
        response = requests.post(API_URL, params=params, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
        # Extract the first text part of the first candidate
        candidates = data.get("candidates", [])
        if candidates:
            parts = candidates[0].get("content", {}).get("parts", [])
            if parts:
                return parts[0].get("text", "")
        return ""
    except Exception as e:
        # In case of any error, return a placeholder with error info
        return f"[LLM error: {str(e)}]"
