import tiktoken   Import "tiktoken" could not be resolved

encoding = tiktoken.encoding_for_model("gpt-4o-mini")
text = "Chatgpt is great!"
tokens = encoding.encode(text)
print(tokens)           #list of integer token IDs
print(lens(tokens))     #token

