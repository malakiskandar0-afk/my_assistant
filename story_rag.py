import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


with open("story.txt", "r", encoding="utf-8") as file:
    story = file.read()


def chunk_story(text):
    chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]
    return chunks


story_chunks = chunk_story(story)

print(f"Number of chunks: {len(story_chunks)}")


def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


embedding = get_embedding(story_chunks[0])

print(type(embedding))
print(len(embedding))
print(embedding[:10])