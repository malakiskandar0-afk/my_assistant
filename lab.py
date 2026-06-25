import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

messages = [
    {
        "role": "user",
        "content": "apple"
    },
    {
        "role": "assistant",
        "content": "apple :: noun :: a round fruit that grows on trees :: fruit"
    },
    {
        "role": "user",
        "content": "car"
    },
    {
        "role": "assistant",
        "content": "car :: noun :: a road vehicle with four wheels :: transport"
    },
    {
        "role": "user",
        "content": "river"
    }
]

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    temperature=0,
    max_tokens=100
)

print(response.choices[0].message.content)