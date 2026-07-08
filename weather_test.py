import os
import json
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

SYSTEM_PROMPT = """
You are a friendly weather assistant.
Your goal is to answer questions about the weather.
If the user asks about weather, use the get_weather tool.
Give short and clear answers.
"""

tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the current weather for a given city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name, e.g. Cairo"},
                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}
            },
            "required": ["city"]
        }
    }
}]

conversation_history = []

def get_weather(city, unit="celsius"):
    weather_url = "https://api.openweathermap.org/data/2.5/weather"

    api_unit = "metric" if unit == "celsius" else "imperial"

    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": api_unit
    }

    response = requests.get(weather_url, params=params)
    response.raise_for_status()

    data = response.json()

    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "unit": unit,
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
        "condition": data["weather"][0]["description"]
    }

def chat(user_message):
    conversation_history.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.5,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            *conversation_history
        ],
        tools=tools
    )

    message = response.choices[0].message

    if message.tool_calls:
        tool_call = message.tool_calls[0]
        arguments = json.loads(tool_call.function.arguments)

        try:
            weather_result = get_weather(
                city=arguments["city"],
                unit=arguments.get("unit", "celsius")
            )
        except Exception as e:
            weather_result = {"error": str(e)}

        conversation_history.append(message)
        conversation_history.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(weather_result)
        })

        final_response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0.5,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *conversation_history
            ]
        )

        reply = final_response.choices[0].message.content

    else:
        reply = message.content

    conversation_history.append({"role": "assistant", "content": reply})
    return reply

print("\nYour weather assistant is ready. Type quit to exit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        break

    response = chat(user_input)
    print(f"\nAssistant: {response}\n")