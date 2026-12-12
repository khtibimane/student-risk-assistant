from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents="Say hello in one short sentence.",
)
print(response.text)
