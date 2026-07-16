import os
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


with open("story.txt", "r", encoding="utf-8") as file:
    story = file.read()


def chunk_story(text):
    chunks = [
        chunk.strip()
        for chunk in text.split("\n\n")
        if chunk.strip()
    ]
    return chunks


def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )

    return response.data[0].embedding


def cosine_similarity(vector1, vector2):
    vector1 = np.array(vector1)
    vector2 = np.array(vector2)

    similarity = np.dot(vector1, vector2) / (
        np.linalg.norm(vector1) * np.linalg.norm(vector2)
    )

    return similarity


story_chunks = chunk_story(story)

print(f"Number of chunks: {len(story_chunks)}")


story_embeddings = []

for chunk in story_chunks:
    embedding = get_embedding(chunk)
    story_embeddings.append(embedding)


def search_story(question, top_k=5):
    question_embedding = get_embedding(question)

    scored_chunks = []

    for chunk, chunk_embedding in zip(
        story_chunks,
        story_embeddings
    ):
        score = cosine_similarity(
            question_embedding,
            chunk_embedding
        )

        scored_chunks.append((score, chunk))

    scored_chunks.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return scored_chunks[:top_k]


question = "What did Elena do when she found Tomas in the tide pool?"

results = search_story(question)

print("\nQuestion:")
print(question)

print("\nTop matching chunks:")

for position, (score, chunk) in enumerate(
    results,
    start=1
):
    print(f"\n----- Result {position} -----")
    print(f"Similarity score: {score}")
    print(chunk)