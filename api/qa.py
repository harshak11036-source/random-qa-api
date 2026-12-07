from http.server import BaseHTTPRequestHandler
import json
import random

QA_PAIRS = [
    {"question": "What is AWS Lambda?",
     "answer": "A serverless compute service that runs your code in response to events."},
    {"question": "What is Amazon S3?",
     "answer": "An object storage service for storing and retrieving any amount of data."},
    {"question": "What is IAM?",
     "answer": "A service to securely manage access and permissions to AWS resources."},
    {"question": "What is Amazon EC2?",
     "answer": "A service that provides resizable virtual servers in the cloud."},
    {"question": "What is DynamoDB?",
     "answer": "A fully managed, serverless NoSQL key-value and document database."},
    {"question": "What is API Gateway?",
     "answer": "A service to create, publish, secure and manage APIs at any scale."},
    {"question": "What is a VPC?",
     "answer": "A logically isolated virtual network in the cloud."},
    {"question": "What is AWS KMS?",
     "answer": "A service to create and control encryption keys."},
]


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        qa = random.choice(QA_PAIRS)
        body = json.dumps(qa).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)