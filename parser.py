# prompt_parser/parser.py
from google import genai
from google.genai import types
import json, os

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# ✅ SYSTEM PROMPT = AI's role and instructions
SYSTEM_PROMPT = """You are a jewelry CAD operations parser. Given a user's
natural language instruction about modifying a jewelry piece, extract structured parameters.

You have access to these operations:

1. DOMING - curving a flat surface upward/downward
Parameters:
- dome_height (float, mm): how high the dome rises. Default: 1.0
- dome_type: "spherical"|"elliptical"|"cylindrical". Default: "spherical"
- direction: "up"|"down". Default: "up"
- region: "full"|"center"|"custom". Default: "full"

2. SCOPING - removing material from the underside
Parameters:
- scope_depth (float, mm): how deep to cut. Default: 1.5
- scope_angle (float, degrees): taper angle. Default: 15.0
- scope_type: "conical"|"cylindrical"|"spherical". Default: "conical"
- auto_detect_stones (bool): auto-find positions. Default: true

Respond ONLY with valid JSON, no markdown, no explanation:
{
  "operations": [
    {"type": "doming"|"scoping", "params": {...}, "order": 1}
  ],
  "reasoning": "Brief explanation"
}
"""

def parse_prompt(user_prompt: str, mesh_metadata: dict) -> dict:
    context = f"""
Mesh metadata:
- Dimensions: {mesh_metadata['width']:.2f} x {mesh_metadata['depth']:.2f} x {mesh_metadata['height']:.2f} mm
- Triangle count: {mesh_metadata['num_triangles']:,}
- Detected stones: {json.dumps(mesh_metadata.get('stone_settings', []))}

User instruction: {user_prompt}
"""
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite"),
        contents=context,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.1,
            response_mime_type="application/json",
        )
    )
    return json.loads(response.text)


# ✅ USER PROMPT = the actual jewelry instruction
if __name__ == "__main__":
    mesh_metadata = {
        "width":          28.48,
        "depth":          17.36,
        "height":         3.68,
        "num_triangles":  395854,
        "stone_settings": []
    }

    # ✅ THIS is where your prompt goes — NOT in SYSTEM_PROMPT
    user_prompt = "Dome the surface 1mm with even curvature, scope 3 stone settings from below at 15-degree taper."

    result = parse_prompt(user_prompt, mesh_metadata)
    print(json.dumps(result, indent=2))
