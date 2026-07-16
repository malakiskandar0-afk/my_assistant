import os
import json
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

        scored_chunks.append(
            {
                "score": float(score),
                "chunk": chunk
            }
        )

    scored_chunks.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return scored_chunks[:top_k]


tools = [
    {
        "type": "function",
        "function": {
            "name": "search_story",
            "description": (
                "Search the story for the sections most relevant "
                "to the user's question."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string",
                        "description": (
                            "The user's question about the story."
                        )
                    }
                },
                "required": ["question"],
                "additionalProperties": False
            }
        }
    }
]


def answer_story_question(question):
    messages = [
        {
            "role": "system",
            "content": (
                "You answer questions only using information retrieved "
                "from the story. Use the search_story tool before answering. "
                "Do not use outside knowledge or make up missing details. "
                "If the retrieved story sections do not contain the answer, "
                "say that the story does not provide that information."
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    first_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools,
        tool_choice="required"
    )

    assistant_message = first_response.choices[0].message

    messages.append(assistant_message)

    for tool_call in assistant_message.tool_calls:
        if tool_call.function.name == "search_story":
            arguments = json.loads(
                tool_call.function.arguments
            )

            search_results = search_story(
                arguments["question"]
            )

            tool_output = json.dumps(
                search_results,
                ensure_ascii=False
            )

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": tool_output
                }
            )

    final_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    return final_response.choices[0].message.content


question = input("\nAsk a question about the story: ")

answer = answer_story_question(question)

print("\nAnswer:")
print(answer)