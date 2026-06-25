import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

messages = [
    {
        "role": "user",
        "content": "Explain artificial intelligence in a detailed paragraph."
    }
]

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    temperature=0,
    max_tokens=500
)

print("Response:")
print(response.choices[0].message.content)

print("\nFinish reason:")
print(response.choices[0].finish_reason)