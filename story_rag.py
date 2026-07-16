with open("story.txt", "r", encoding="utf-8") as file:
    story = file.read()


def chunk_story(text):
    chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]
    return chunks


story_chunks = chunk_story(story)

print(f"Number of chunks: {len(story_chunks)}")

for i, chunk in enumerate(story_chunks, start=1):
    print(f"\n----- Chunk {i} -----")
    print(chunk)