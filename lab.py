import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

topic = input("Enter a topic word: ")

messages = [
    {
        "role": "system",
        "content": "You are a calm and friendly study tutor."
    },
    {
        "role": "user",
        "content": "python"
    },
    {
        "role": "assistant",
        "content": "Term: python\nDefinition: a programming language used for building software and AI projects\nExample: Python can be used to create a chatbot.\nCategory: technology"
    },
    {
        "role": "user",
        "content": "photosynthesis"
    },
    {
        "role": "assistant",
        "content": "Term: photosynthesis\nDefinition: the process plants use to make food from sunlight, water, and carbon dioxide\nExample: Photosynthesis helps plants grow.\nCategory: science"
    },
    {
        "role": "user",
        "content": topic
    }
]

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    temperature=0,
    max_tokens=150
)

print("\n--- Flashcard ---")
print(response.choices[0].message.content)