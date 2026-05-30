from fastapi import FastAPI, UploadFile, File
import boto3
import json

app = FastAPI()

BUCKET_NAME = "mcq-paper-checker-mihir"

QUEUE_URL = "https://sqs.eu-north-1.amazonaws.com/320503430660/mcq-processing-queue"

s3 = boto3.client(
    "s3",
    region_name="eu-north-1"
)

sqs = boto3.client(
    "sqs",
    region_name="eu-north-1"
)


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    # Upload CSV to S3
    s3.upload_fileobj(
        file.file,
        BUCKET_NAME,
        file.filename
    )

    # Send job to SQS
    sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps({
            "filename": file.filename
        })
    )

    return {
        "message": "Uploaded to S3 and queued for processing",
        "filename": file.filename
    }