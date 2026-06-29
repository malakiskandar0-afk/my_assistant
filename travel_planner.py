import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

TRAVEL_SCHEMA = {
    "type": "object",
    "properties": {
        "destination": {"type": "string"},
        "number_of_days": {"type": "integer"},
        "daily_activities": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "day": {"type": "integer"},
                    "activities": {
                        "type": "array",
                        "items": {"type": "string"}
                    }
                },
                "required": ["day", "activities"]
            }
        },
        "estimated_budget": {
            "type": "object",
            "properties": {
                "currency": {"type": "string"},
                "amount": {"type": "number"}
            },
            "required": ["currency", "amount"]
        },
        "travel_tips": {
            "type": "array",
            "items": {"type": "string"}
        }
    },
    "required": [
        "destination",
        "number_of_days",
        "daily_activities",
        "estimated_budget",
        "travel_tips"
    ]
}

destination = input("Enter destination: ")
number_of_days = int(input("Enter number of days: "))

user_prompt = f"Create a {number_of_days}-day travel itinerary for {destination}."

response = client.chat.completions.create(
    model="gpt-4o-mini",
    temperature=0.7,
    max_tokens=900,
    messages=[
        {"role": "system", "content": "You are a travel planner. Always return valid JSON that matches the required schema."},
        {"role": "user", "content": user_prompt}
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "travel_itinerary",
            "schema": TRAVEL_SCHEMA
        }
    }
)

result = json.loads(response.choices[0].message.content)

print("\nDestination:", result["destination"])
print("Number of days:", result["number_of_days"])

print("\nDaily Activities:")
for day in result["daily_activities"]:
    print(f"Day {day['day']}:")
    for activity in day["activities"]:
        print("-", activity)

print("\nEstimated Budget:")
print(result["estimated_budget"]["currency"], result["estimated_budget"]["amount"])

print("\nTravel Tips:")
for tip in result["travel_tips"]:
    print("-", tip)

print("\nFinish reason:", response.choices[0].finish_reason)