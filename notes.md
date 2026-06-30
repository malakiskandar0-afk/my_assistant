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

# Practical Task 5 – Validation & Error Handling

## Challenge 1 – Validate the Human Before the API Does

### Validation Rules
- The destination must not be empty or contain only numbers.
- The number of days must be a whole number between 1 and 30.

### Before This Challenge
If the user entered text such as "abc" for the number of days, the program crashed with a ValueError because Python attempted to convert the input into an integer using `int()`. If the destination was left empty, the empty value was sent directly to the API without any validation.

### After This Challenge
The program now validates both user inputs before making the API request. Invalid destinations (empty or only numbers) and invalid day values (non-numeric, less than 1, or greater than 30) display clear error messages and repeatedly prompt the user until valid input is entered.

## Challenge 2 – Don't Trust Valid JSON Either

### Approach Used
I used manual validation with if statements and isinstance() checks because the program is small and only needs to validate a few fields. This approach is simple, easy to understand, and does not require any external libraries.

### Validation Checks
- destination must exist and be a string.
- number_of_days must exist and be an integer.
- daily_activities must exist and be a list.
- estimated_budget must exist and be an object (dictionary).
- travel_tips must exist and be a list.

### Test Performed
I created a validation function called `validate_itinerary()` that checks the JSON before the itinerary is printed. If any required field is missing or has the wrong data type, the function raises a `ValueError` instead of allowing invalid data to be used.

## Challenge 3 – Handle the API Saying No

### Exception Types Handled
- AuthenticationError
- RateLimitError
- APIConnectionError
- BadRequestError

### How I Triggered a Failure
To trigger an AuthenticationError, I temporarily replaced my OpenAI API key in the .env file with an invalid value ("abc"). When I ran the program, it displayed a friendly error message instead of crashing. After testing, I restored the original API key.

### Program Behavior Before This Challenge
If the API request failed, the program would terminate with a Python traceback that was difficult for the user to understand.

### Program Behavior After This Challenge
The program now catches specific OpenAI API exceptions and displays clear, user-friendly error messages instead of a raw traceback. Authentication errors, connection errors, rate limit errors, and bad request errors are each handled separately.

## Challenge 4 – Decide What Deserves a Retry

### Retry Policy
- Empty destination: No retry. The user must enter a valid destination.
- Destination with only numbers: No retry. The user must enter a real place name.
- Invalid number of days: No retry. The user must correct the input.
- Missing itinerary field: No retry. The response is invalid and should not be trusted.
- Wrong itinerary field type: No retry. The response is invalid and should not be trusted.
- AuthenticationError: No retry. The API key must be fixed first.
- BadRequestError: No retry. The request settings or code must be fixed first.
- APIConnectionError: Retry automatically up to 3 times because connection issues may be temporary.
- RateLimitError: Retry automatically up to 2 times after waiting because the API may become available again.

### If Users Complained
If users said the app retries forever, I would reduce the retry count first. If users said the app gives up too fast, I would increase the retry count before changing the rest of the policy.