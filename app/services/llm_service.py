import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

# Load .env from the project root
load_dotenv(Path(__file__).resolve().parents[2] / ".env")


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_test_cases(context: str):

    prompt = f"""
You are an expert Software QA Engineer.

IMPORTANT RULES:
1. Use ONLY the information contained in the documentation below.
2. Do NOT invent requirements.
3. Do NOT assume device features that are not explicitly mentioned.
4. If information is missing, do not create test cases for it.
5. Generate detailed software QA test cases.
6. Return the output in Markdown.

Documentation:

{context}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content