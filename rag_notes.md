# Practical Task 6: Story RAG

## Challenge 1: Why Can't You Just Paste the Whole Story In?

I first tried giving the model the entire story in the prompt and then asked it questions about it. Since the story is short, it answered correctly because all the information was already available in the prompt.

Even though this works for a short story, it wouldn't be a good solution for a much larger document, like a 300-page book. Sending the whole document every time would waste a lot of tokens, cost more money, and make the model slower. It would also become harder for the model to find the exact information needed to answer a specific question.

This is why a retrieval step is useful. Instead of sending the entire story every time, the program first searches for the most relevant section based on the user's question and only sends that part to the model. This makes the process faster, more efficient, and helps the model focus only on the relevant part of the story instead of searching through the whole document or making assumptions.

### What I observed

I asked the question:

**"Who rescued Tomas after the shipwreck?"**

The model answered that **Elena Voss** rescued him by finding him on the rocks below the lighthouse and bringing him inside. The answer was correct because the whole story had been provided in the prompt.

## Challenge 2: Breaking the Story into Searchable Pieces

For this task, I decided to split the story into paragraphs because each paragraph usually describes one event, idea, or part of the story. This keeps related information together and makes it easier to search for the correct section later.

There are different ways the story could be split, such as by sentence, by a fixed number of words, or by characters. I chose paragraphs because they are natural boundaries in the story and are less likely to separate important details.

Splitting the story in the middle of a sentence could make the chunk confusing or incomplete. It could also separate a cause from its result, which might make it harder for the model to understand the meaning of that part.

I did not use overlapping chunks for this story because the paragraphs already keep the events together clearly. However, overlap could be useful for a longer document where important information continues across different sections.

After running the code, the story was split into 11 chunks. Each chunk represents one paragraph from the story. I believe this is a suitable size for this task because the chunks are not too large, but they still contain enough context to understand what is happening.

## Challenge 3: Representing Meaning, Not Just Words

After splitting the story into chunks, I needed a way to compare the meaning of the text instead of only matching exact words. For this, I used OpenAI's Embeddings API.

I sent the first story chunk to the `text-embedding-3-small` model. The API returned a Python list containing 1536 decimal numbers. These numbers form an embedding, which is a numerical representation of the meaning of the text.

The individual numbers do not have a clear meaning by themselves. However, the full list can be compared with another embedding. Texts with similar meanings should have embeddings that are closer to each other, even when they use different wording.

This will allow the program to create an embedding for the user's question and compare it with the embeddings of the story chunks to find the most relevant section.

## Challenge 4: Finding the Right Piece

After generating embeddings for all the story chunks, I created an embedding for the user's question and compared it with every chunk using cosine similarity.

Cosine similarity measures how close two embeddings are based on their direction. A higher score means the question and the chunk are more similar in meaning.

At first, I returned only the single highest-scoring chunk, but it selected a related paragraph instead of the exact paragraph containing the answer. I changed the search function to return the top five chunks instead.

I tested the question:

**"What did Elena do when she found Tomas in the tide pool?"**

The correct paragraph appeared as Result 5. It explained that Elena found him face-down in the tide pool, dragged him above the waterline, and brought him inside.

This test showed that the retrieval step was working, but it also showed that the highest similarity score does not always contain the exact answer. Returning several chunks gives the model more context and reduces the chance of missing the correct information.

## Challenge 5: Wiring It Into the LLM

For the final challenge, I connected the retrieval function to the language model as a tool called `search_story`.

The tool takes the user's question as input and returns the five most relevant story chunks together with their similarity scores. The model is instructed to call this tool before answering and to use only the retrieved story content.

The full process is:

User asks a question  
→ the question is sent to the model  
→ the model calls the `search_story` tool  
→ the program creates an embedding for the question  
→ the question embedding is compared with all story chunk embeddings  
→ the top matching chunks are returned to the model  
→ the model reads the retrieved chunks  
→ the model gives a final answer grounded in the story

I tested the question:

**"Who originally owned the compass?"**

The model answered that the compass originally belonged to Henrik Voss, Elena's grandfather. This answer was supported by the retrieved sections of the story.

The model is also told not to use outside knowledge or guess. If the retrieved sections do not contain the answer, it should say that the story does not provide that information.