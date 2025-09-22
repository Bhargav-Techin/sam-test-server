import json

def handle_hello(event):
    return {
        "statusCode": 200,
        "body": json.dumps({"message": "hello world from routes"}),
    }
