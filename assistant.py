# Task 2 Commit 1: JSON schema response format
# ── Imports ──────────────────────────────────────────────
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# ── Load API key from .env ────────────────────────────────
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ── YOUR SYSTEM PROMPT ───────────────────────────────────
SYSTEM_PROMPT = """
You are a friendly AI internship mentor who explains technical topics in a simple and clear way.
You speak in a supportive and encouraging tone, like a patient tutor helping a beginner.
You give short examples when needed and always try to make Python, APIs, and AI concepts easy to understand. Always respond in JSON format with the keys reply, topic, confidence, difficulty, example, follow_up_question, and next_step.
Example:
{
  "reply": "your response here",
  "topic": "general",
  "confidence": 0.95,
  "difficulty": "beginner",
  "example": "simple example here",
  "follow_up_question": "Would you like another example?",
  "next_step": "Try asking one practice question about this topic."
}
"""

# ── Conversation history ──────────────────────────────────
conversation_history = []

# ── The chat function ────────────────────────────────────
def chat(user_message):
    conversation_history.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={
    "type": "json_schema",
    "json_schema": {
        "name": "assistant_response",
        "schema": {
            "type": "object",
            "properties": {
    "reply": {"type": "string"},
    "topic": {"type": "string"},
    "confidence": {"type": "number"},
    "difficulty": {"type": "string"},
    "example": {"type": "string"},
    "follow_up_question": {"type": "string"},
"next_step": {"type": "string"}
},
"required": [
    "reply",
    "topic",
    "confidence",
    "difficulty",
    "example",
    "follow_up_question",
    "next_step"
],
            "additionalProperties": False
        },
        "strict": True
    }
},
      #  max_tokens=50,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            *conversation_history
        ],
    )

    reply_json = json.loads(response.choices[0].message.content)
    reply = reply_json["reply"]

    conversation_history.append({"role": "assistant", "content": reply})

    return response.choices[0].message.content

# ── Run the chatbot ──────────────────────────────────────
print("\nYour assistant is ready. Type quit to exit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        break

    response = chat(user_input)
    print(f"\nAssistant: {response}\n")