import boto3
import json
import os

from evaluator import evaluate_mcq

from sqlalchemy import create_engine, text

QUEUE_URL = "https://sqs.eu-north-1.amazonaws.com/320503430660/mcq-processing-queue"

BUCKET_NAME = "mcq-paper-checker-mihir"

s3 = boto3.client(
    "s3",
    region_name="eu-north-1"
)

sqs = boto3.client(
    "sqs",
    region_name="eu-north-1"
)

engine = create_engine(
    "postgresql+psycopg2://mcquser:mcq14258@localhost:5432/mcqdb"
)

os.makedirs("downloads", exist_ok=True)

print("Worker started...")

while True:

    response = sqs.receive_message(
        QueueUrl=QUEUE_URL,
        MaxNumberOfMessages=1,
        WaitTimeSeconds=10
    )

    messages = response.get("Messages", [])

    if not messages:
        continue

    for message in messages:

        try:

            body = json.loads(
                message["Body"]
            )

            filename = body["filename"]

            local_path = os.path.join(
                "downloads",
                filename
            )

            print(f"Downloading {filename}...")

            s3.download_file(
                BUCKET_NAME,
                filename,
                local_path
            )

            score, total = evaluate_mcq(local_path)

            with engine.connect() as conn:

                existing = conn.execute(
                    text("""
                        SELECT COUNT(*)
                        FROM results
                        WHERE filename = :filename
                    """),
                    {
                        "filename": filename
                    }
                ).scalar()

                if existing == 0:

                    conn.execute(
                        text("""
                            INSERT INTO results
                            (filename, score, total)
                            VALUES
                            (:filename, :score, :total)
                        """),
                        {
                            "filename": filename,
                            "score": score,
                            "total": total
                        }
                    )

                    conn.commit()

                    print(
                        f"Processed {filename} | Score: {score}/{total}"
                    )

                else:

                    print(
                        f"{filename} already processed. Skipping."
                    )

            sqs.delete_message(
                QueueUrl=QUEUE_URL,
                ReceiptHandle=message["ReceiptHandle"]
            )

        except Exception as e:

            print(
                f"Error processing message: {e}"
            )