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