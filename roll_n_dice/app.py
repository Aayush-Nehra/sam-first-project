import json
import random

# import requests


def lambda_handler(event, context):
    print("Roll n sided dice Dice")
    params = event.get("queryStringParameters", {}) or {}
    no_of_sides = params.get("no_of_sides")

    if no_of_sides is None:
        return {"statusCode": 400, "body": "Missing 'value' query parameter"}

    # Check if it's an integer
    try:
        value = int(no_of_sides)
    except ValueError:
        return {"statusCode": 400, "body": "'value' must be an integer"}

    result = rollDice(value)

    try:
        return {
            "statusCode": 200,
            "body": json.dumps({"message": result}),
        }
    except:
        print("Amn Error occured")


def rollDice(num_of_sides: int):
    return random.randint(1, num_of_sides)
