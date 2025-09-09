import json
import boto3
import os
import uuid
from datetime import datetime
 
# --------- Clients ---------
# SES stays in the Lambda region (eu-north-1)
ses = boto3.client('ses', region_name=os.environ['SES_REGION'])
 
# DynamoDB is in us-east-1 (your table region)
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table(os.environ['DDB_TABLE'])  # DynamoDB table name from env
 
# --------- Environment Variables ---------
SOURCE_EMAIL = os.environ['SOURCE_EMAIL']  # Verified sender
DEST_EMAIL = os.environ['DEST_EMAIL']      # Verified recipient
 
def lambda_handler(event, context):
    try:
        # ---- Debug: log incoming event ----
        print("EVENT:", json.dumps(event))
 
        # ---- Parse body from API Gateway ----
        body_raw = event.get("body", "{}")
        if event.get("isBase64Encoded", False):
            import base64
            body_raw = base64.b64decode(body_raw).decode("utf-8")
        body = json.loads(body_raw)
 
        name = body.get("name")
        email = body.get("email")
        message = body.get("message")
 
        # ---- Validate inputs ----
        if not name or not email or not message:
            return {
                "statusCode": 400,
                "headers": {
                    "Access-Control-Allow-Origin": "*",
                    "Access-Control-Allow-Headers": "Content-Type",
                    "Access-Control-Allow-Methods": "OPTIONS,POST"
                },
                "body": json.dumps({
                    "status": "error",
                    "message": "Invalid input: missing name, email, or message",
                    "rawBody": body_raw
                })
            }
 
        # ---- Store in DynamoDB (us-east-1) ----
        submission_id = str(uuid.uuid4())
        timestamp = datetime.utcnow().isoformat()
        table.put_item(Item={
            "id": submission_id,
            "name": name,
            "email": email,
            "message": message,
            "timestamp": timestamp
        })
 
        # ---- Send email via SES (eu-north-1) ----
        response = ses.send_email(
            Source=SOURCE_EMAIL,
            Destination={'ToAddresses': [DEST_EMAIL]},
            Message={
                'Subject': {'Data': f"Contact Form Submission from {name}"},
                'Body': {'Text': {'Data': f"Name: {name}\nEmail: {email}\nMessage:\n{message}"}}
            },
            ReplyToAddresses=[email]
        )
 
        # ---- Return success ----
        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Headers": "Content-Type",
                "Access-Control-Allow-Methods": "OPTIONS,POST"
            },
            "body": json.dumps({
                "status": "success",
                "messageId": response["MessageId"],
                "ddbId": submission_id
            })
        }
 
    except Exception as e:
        print("ERROR:", str(e))
        return {
            "statusCode": 500,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Headers": "Content-Type",
                "Access-Control-Allow-Methods": "OPTIONS,POST"
            },
            "body": json.dumps({"status": "error", "message": str(e)})
        }