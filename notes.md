# Prompt Lab — Findings

## Challenge 1 — System vs User Messages

I tested the villain personality by putting the instruction in both the system message and the user message.

The system message controls how the assistant behaves throughout the conversation. When I placed the villain instruction there, the assistant answered every normal question like a movie villain.

The user message is where the actual request or question goes. When I put the villain instruction in the user message, the assistant followed it only for that specific request.

From this experiment, I learned that the system message is best for setting the assistant's personality, role, or rules, while the user message should contain the task or question I want the assistant to answer.

## Challenge 2 — Temperature
Temperature controls how random or creative the model's responses are. The temperature range is from 0 to 2.

When I set the temperature to 0, the assistant gave the same answer every time I asked the same question. This makes the responses predictable and consistent.

When I increased the temperature to 2, the answers became much more creative and different each time. At the highest value, the model even started producing some unusual or nonsensical text.

I would use a low temperature for tasks like customer support, coding, or answering factual questions where consistency is important. I would use a higher temperature for creative writing, brainstorming, or generating ideas.

## Challenge 3 — Max Tokens
Max tokens controls the maximum number of tokens the model can generate in its response. A token is roughly a word or part of a word.

I first set max_tokens to 10, which caused the response to stop before it finished. The finish_reason was "length", meaning the model reached the maximum token limit.

I then increased max_tokens until the response completed naturally. This time the finish_reason was "stop", meaning the model finished generating its answer without being cut off.

Limiting max_tokens is useful because it helps control API costs, improves response speed, and prevents unnecessarily long outputs.

## Challenge 4 — Few-Shot Prompting
Few-shot prompting teaches the model by showing examples instead of explaining what to do.

I added example conversations using the user and assistant message roles. The assistant learned the pattern from the examples and followed the same format for a new word without being told the format.

Showing examples helps the model recognize the pattern and continue using it for similar inputs.

This technique is called few-shot prompting. It is different from zero-shot prompting because zero-shot only gives the task, while few-shot provides examples before asking the real question.

## Stretch Challenge
I created a flashcard generator that combines everything I learned in this lab.

I used a system message to make the assistant act like a friendly study tutor. I used few-shot prompting by showing two example flashcards before asking for a new topic. I set the temperature to 0 so the same topic always produces a consistent flashcard. I also set max_tokens to 150 so the flashcard has enough space to finish without being cut off.