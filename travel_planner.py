import os
import json
from openai import OpenAI, AuthenticationError, RateLimitError, APIConnectionError, BadRequestError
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


def validate_itinerary(data):
    required_fields = [
        "destination",
        "number_of_days",
        "daily_activities",
        "estimated_budget",
        "travel_tips"
    ]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")

    if not isinstance(data["destination"], str):
        raise ValueError("destination must be a string")

    if not isinstance(data["number_of_days"], int):
        raise ValueError("number_of_days must be an integer")

    if not isinstance(data["daily_activities"], list):
        raise ValueError("daily_activities must be a list")

    if not isinstance(data["estimated_budget"], dict):
        raise ValueError("estimated_budget must be an object")

    if not isinstance(data["travel_tips"], list):
        raise ValueError("travel_tips must be a list")


while True:
    destination = input("Enter destination: ").strip()

    if destination == "":
        print("Destination cannot be empty. Please try again.")
    elif destination.isdigit():
        print("Destination cannot be only numbers. Please enter a real place.")
    else:
        break

while True:
    try:
        number_of_days = int(input("Enter number of days: "))

        if number_of_days <= 0:
            print("Number of days must be greater than 0.")
        elif number_of_days > 30:
            print("Number of days is too high. Please enter 30 or less.")
        else:
            break

    except ValueError:
        print("Please enter a valid number, like 3 or 7.")

user_prompt = f"Create a {number_of_days}-day travel itinerary for {destination}."

try:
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

except AuthenticationError:
    print("Authentication failed. Please check your API key.")
    exit()

except RateLimitError:
    print("Rate limit reached. Please wait a moment and try again.")
    exit()

except APIConnectionError:
    print("Connection error. Please check your internet connection and try again.")
    exit()

except BadRequestError:
    print("Bad request. Please check the request settings and try again.")
    exit()

result = json.loads(response.choices[0].message.content)

validate_itinerary(result)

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