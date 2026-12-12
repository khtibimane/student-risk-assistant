import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()
client = genai.Client()

# Add a second model name here later, copied from AI Studio, to use as a fallback.
MODELS = ["gemini-3.5-flash-lite"]


def ask_gemini(prompt):
    """Send a prompt to Gemini. Retry if busy or rate-limited; skip to the next model otherwise."""
    for model in MODELS:
        for attempt in range(2):
            try:
                response = client.models.generate_content(model=model, contents=prompt)
                return response.text
            except errors.ServerError as error:       # 503: model is busy, wait and retry
                print(f"{model} busy (try {attempt + 1}): {str(error)[:60]}")
                time.sleep(3)
            except errors.ClientError as error:
                if error.code == 429 and attempt == 0:   # rate limit: wait, then try once more
                    print(f"{model} rate limited, waiting 15s: {str(error)[:60]}")
                    time.sleep(15)
                    continue
                print(f"{model} failed: {str(error)[:60]}")   # 404 etc: retrying won't help
                break
    return None


def write_outreach_message(result):
    """Turn a risk result (from check_student) into a draft message for staff."""
    if not result["at_risk"]:
        return None

    reasons = "; ".join(result["reasons"])

    prompt = f"""You help staff at a community arts school (music and dance).
A student's attendance or progress needs attention for this reason: {reasons}.

Write a short, kind message (3 sentences) that staff can send to the student's family.
Rules:
- Use only the facts given above. Do not invent dates, lesson counts, names, or causes.
- Do not blame the student or the family.
- Never use the words "flagged", "at risk", or "struggling", and do not label the student in any way.
- Offer to talk about how the school can help.
"""
    message = ask_gemini(prompt)
    return message or "Could not generate a message right now. Please try again."
