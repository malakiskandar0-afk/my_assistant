import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Invent a name for a coffee shop."}
]

print("Temperature 2:")
for i in range(3):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=2,
        max_tokens=50
    )
    print(response.choices[0].message.content)