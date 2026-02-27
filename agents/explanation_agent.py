from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

def generate_explanation(profile, result):

    prompt = f"""
You are a financial compliance explanation assistant.

STRICT RULES:
- Do NOT provide recommendations.
- Do NOT suggest actions.
- Do NOT give advice.
- Only explain why the eligibility decision was made.
- Keep explanation factual and neutral.

Startup Profile:
{profile}

Evaluation Result:
{result}

Provide structured explanation.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        max_tokens=200
    )

    return response.choices[0].message.content.strip()