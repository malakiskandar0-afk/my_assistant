# Practical Task 6: Story RAG

## Challenge 1: Why Can't You Just Paste the Whole Story In?

I first tried giving the model the entire story in the prompt and then asked it questions about it. Since the story is short, it answered correctly because all the information was already available in the prompt.

Even though this works for a short story, it wouldn't be a good solution for a much larger document, like a 300-page book. Sending the whole document every time would waste a lot of tokens, cost more money, and make the model slower. It would also become harder for the model to find the exact information needed to answer a specific question.

This is why a retrieval step is useful. Instead of sending the entire story every time, the program first searches for the most relevant section based on the user's question and only sends that part to the model. This makes the process faster, more efficient, and helps the model focus only on the relevant part of the story instead of searching through the whole document or making assumptions.

### What I observed

I asked the question:

**"Who rescued Tomas after the shipwreck?"**

The model answered that **Elena Voss** rescued him by finding him on the rocks below the lighthouse and bringing him inside. The answer was correct because the whole story had been provided in the prompt.