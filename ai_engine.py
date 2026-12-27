from google import genai

from config import get_gemini_api_key


def generate_text(prompt: str, model: str = "gemini-3.5-flash-lite") -> str:
    if not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    client = genai.Client(api_key=get_gemini_api_key())
    response = client.models.generate_content(model=model, contents=prompt)
    return response.text or ""


def ask_ai(prompt: str, model: str = "gemini-3.5-flash-lite") -> str:
    return generate_text(prompt, model)
