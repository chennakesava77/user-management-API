import json
import boto3
import os

# Environment
TABLE_NAME = os.environ["TABLE_NAME"]

# AWS resources
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):
    try:
        # HTTP API v2 method
        method = event["requestContext"]["http"]["method"]
        print(f"Request method: {method}, RequestId: {context.aws_request_id}")

        # ---------------- POST /users ----------------
        if method == "POST":
            body = json.loads(event.get("body", "{}"))

            if not body.get("UserId") or not body.get("email"):
                return response(400, {
                    "error": "UserId and email are required"
                })

            table.put_item(Item=body)
            return response(200, {
                "message": "User created"
            })

        # ---------------- GET /users ----------------
        if method == "GET":
            params = event.get("queryStringParameters") or {}
            user_id = params.get("UserId")

            if not user_id:
                return response(400, {
                    "error": "UserId is required"
                })

            result = table.get_item(Key={"UserId": user_id})
            return response(200, result.get("Item", {}))

        # ---------------- PUT /users ----------------
        if method == "PUT":
            body = json.loads(event.get("body", "{}"))

            if not body.get("UserId"):
                return response(400, {
                    "error": "UserId is required"
                })

            table.put_item(Item=body)
            return response(200, {
                "message": "User updated"
            })

        # ---------------- DELETE /users ----------------
        if method == "DELETE":
            params = event.get("queryStringParameters") or {}
            user_id = params.get("UserId")

            if not user_id:
                return response(400, {
                    "error": "UserId is required"
                })

            table.delete_item(Key={"UserId": user_id})
            return response(200, {
                "message": "User deleted"
            })

        return response(405, {
            "error": "Method not allowed"
        })

    except Exception as e:
        print("Error:", str(e))
        return response(500, {
            "error": "Internal Server Error"
        })
