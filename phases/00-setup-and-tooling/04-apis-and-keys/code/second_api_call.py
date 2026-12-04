import os
import json
import urllib.request
import urllib.error
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path.home() / ".config/ai-engineering/.env")

MODEL = os.environ.get("LLM_MODEL", "gemini-3.5-flash-lite")


def call_with_sdk():
    try:
        from google import genai
        from google.genai import errors
    except ImportError:
        print("Install the SDK: uv pip install google-genai")
        return

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Set GEMINI_API_KEY environment variable first")
        return

    client = genai.Client(api_key=api_key)

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents="What is a neural network in one sentence?",
            config={"max_output_tokens": 256}
        )

        print(f"SDK response: {response.text}")
        print(
            f"Tokens used: "
            f"{response.usage_metadata.prompt_token_count} in, "
            f"{response.usage_metadata.candidates_token_count} out"
        )

    except errors.APIError as error:
        print(f"SDK HTTP status: {error.code}")
        print(f"SDK error: {error.message}")


def call_raw_http():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Set GEMINI_API_KEY environment variable first")
        return

    url = (
        "https://generativelanguage.googleapis.com"
        f"/v1beta/models/{MODEL}:generateContent"
    )

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    }

    body = json.dumps({
        "contents": [{
            "role": "user",
            "parts": [{
                "text": "What is a neural network in one sentence?"
            }]
        }],
        "generationConfig": {
            "maxOutputTokens": 256
        }
    }).encode()

    req = urllib.request.Request(
        url, data=body, headers=headers, method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read())

            parts = result["candidates"][0]["content"]["parts"]
            text = "".join(
                part.get("text", "")
                for part in parts
                if not part.get("thought", False)
            )

            usage = result.get("usageMetadata", {})

            print(f"HTTP status: {resp.status}")
            print(f"Raw HTTP response: {text}")
            print(
                f"Tokens used: "
                f"{usage.get('promptTokenCount', 0)} in, "
                f"{usage.get('candidatesTokenCount', 0)} out"
            )

    except urllib.error.HTTPError as error:
        print(f"Raw HTTP status: {error.code}")
        print(error.read().decode())


if __name__ == "__main__":
    print("=== API Calls ===\n")
    print(f"Model: {MODEL}\n")
    print("1. Using the SDK:")
    call_with_sdk()
    print("\n2. Using raw HTTP:")
    call_raw_http()