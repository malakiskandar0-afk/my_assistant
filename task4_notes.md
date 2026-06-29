# Practical Task 4 – Structured Output Meets Parameter Tuning

## Challenge 1 – JSON Schema

### JSON Schema

```json
{
  "type": "object",
  "properties": {
    "destination": {
      "type": "string"
    },
    "number_of_days": {
      "type": "integer"
    },
    "daily_activities": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "day": {
            "type": "integer"
          },
          "activities": {
            "type": "array",
            "items": {
              "type": "string"
            }
          }
        },
        "required": [
          "day",
          "activities"
        ]
      }
    },
    "estimated_budget": {
      "type": "object",
      "properties": {
        "currency": {
          "type": "string"
        },
        "amount": {
          "type": "number"
        }
      },
      "required": [
        "currency",
        "amount"
      ]
    },
    "travel_tips": {
      "type": "array",
      "items": {
        "type": "string"
      }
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
```

### Why I chose these data types

- destination: string because it stores the destination name.
- number_of_days: integer because it represents the number of travel days.
- daily_activities: array because there can be multiple days, each containing its own list of activities.
- estimated_budget: object because it stores both the currency and the total amount.
- travel_tips: array because multiple travel tips can be provided.

## Challenge 2 - Build the Planner

The part of the API call that enforces the schema is `response_format`, where I provide the `json_schema` using `TRAVEL_SCHEMA`. This makes sure the response follows the required JSON structure.

I connected the user's input to the prompt by asking the user to enter a destination and the number of days, then inserting those values into an f-string:

`Create a {number_of_days}-day travel itinerary for {destination}.`

I tested the program using **Tokyo** as the destination and **3** as the number of days. The program successfully returned a complete travel itinerary that included the destination, number of days, daily activities, estimated budget, and travel tips. The `finish_reason` was `stop`, showing that the response was completed successfully without being cut off.

## Challenge 3 - Temperature Experiments

I kept the destination as Tokyo and the number of days as 3 for all runs. I also kept max_tokens high enough so the full response could fit.

At temperature 0, the output was mostly consistent. The itinerary stayed predictable, and the activities were similar between runs.

At temperature 0.5, there was more variation. The structure stayed the same, but some activities, restaurants, and travel tips changed.

At temperature 1.2, the responses became more creative and more different from each other. The itinerary still followed the JSON schema, but the activity choices felt less predictable.

The JSON structure did not break during my temperature tests. All required fields were still included, and the finish_reason was `stop`.

Temperature affected the content because it controls how random or creative the model is. However, the schema shape stayed the same because the `response_format` forced the model to return the required JSON structure.