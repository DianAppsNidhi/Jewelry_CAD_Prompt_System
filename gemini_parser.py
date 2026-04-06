from google import genai
import os
import json
import re

GEMINI_MODEL = "gemini-2.5-flash-lite"

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


# Clean Gemini response (remove ```json blocks)
def clean_json(text: str):
    text = text.strip()

    text = re.sub(r"^```json", "", text)
    text = re.sub(r"^```", "", text)
    text = re.sub(r"```$", "", text)

    return text.strip()


def parse_prompt(prompt: str):
    system_prompt = """
    Convert jewelry CAD instructions into structured JSON.

    IMPORTANT:
    - Return ONLY JSON
    - No explanation
    - No markdown

    Format:
    {
        "operations": [
            {
                "type": "dome",
                "height_mm": 1.0
            },
            {
                "type": "scope",
                "stone_count": 3,
                "taper_deg": 15
            }
        ]
    }
    """

    # ✅ FIXED: removed generation_config
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=[system_prompt, prompt]
    )

    raw_text = response.text.strip()

    # Clean markdown if Gemini still sends it
    cleaned_text = clean_json(raw_text)

    try:
        return json.loads(cleaned_text)

    except Exception:
        print("\n❌ RAW RESPONSE:\n", raw_text)
        print("\n❌ CLEANED:\n", cleaned_text)
        raise Exception(f"Invalid JSON from Gemini: {cleaned_text}")