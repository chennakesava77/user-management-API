import json
import boto3
import os

# Initialize DynamoDB table
TABLE_NAME = os.environ['TABLE_NAME']
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(TABLE_NAME)

# Helper function to format responses
def response(code, body):
    return {
        'statusCode': code,
        'headers': {
            'Content-Type': 'application/json'
        },
        'body': json.dumps(body)
    }

# Lambda handler
def lambda_handler(event, context):
    try:
        method = event.get('httpMethod')
        
        # POST - Create a new user
        if method == 'POST':
            body = json.loads(event.get('body', '{}'))
            table.put_item(Item=body)
            return response(200, 'User created')
        
        # GET - Retrieve a user
        elif method == 'GET':
            user_id = event.get('queryStringParameters', {}).get('UserId')
            if not user_id:
                return response(400, 'UserId is required')
            data = table.get_item(Key={'UserId': user_id})
            return response(200, data.get('Item', {}))
        
        # DELETE - Delete a user
        elif method == 'DELETE':
            user_id = event.get('queryStringParameters', {}).get('UserId')
            if not user_id:
                return response(400, 'UserId is required')
            table.delete_item(Key={'UserId': user_id})
            return response(200, 'User deleted')
        
        # Invalid method
        return response(400, 'Invalid request')

    except Exception as e:
        return response(500, {'error': str(e)})
