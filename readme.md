# Cloud-Based MCQ Evaluation System

## Overview

This project is a cloud-based MCQ evaluation system built using Python and AWS services. Users upload student answer sheets in CSV format through a FastAPI API. Uploaded files are stored in Amazon S3, queued for asynchronous processing using Amazon SQS, evaluated by a Dockerized worker running on Amazon EC2, and the results are stored in PostgreSQL.

The system follows an event-driven architecture that decouples file uploads from evaluation tasks, improving scalability, responsiveness, and fault tolerance.

---

## Architecture

```text
User
↓
FastAPI Upload API
↓
Amazon S3
↓
Amazon SQS
↓
Dockerized Worker (EC2)
↓
PostgreSQL

Worker
↓
Prometheus Metrics Endpoint
```

### Workflow

1. User uploads a CSV answer sheet through the FastAPI endpoint.
2. FastAPI uploads the file to Amazon S3.
3. FastAPI sends a processing message to Amazon SQS.
4. A Dockerized worker running on Amazon EC2 continuously polls the queue.
5. The worker downloads the answer sheet from S3.
6. The worker evaluates answers against the answer key.
7. The worker calculates the final score.
8. Results are stored in PostgreSQL.
9. The SQS message is deleted only after successful processing.
10. The worker exposes Prometheus-compatible metrics for monitoring.

---

## Technologies Used

### Backend

* Python
* FastAPI
* SQLAlchemy
* Pandas

### AWS Services

* Amazon S3
* Amazon SQS
* Amazon EC2
* IAM

### Database

* PostgreSQL

### DevOps & Infrastructure

* Docker
* Linux (Amazon Linux 2023)

### Monitoring

* Prometheus Client

---

## Key Features

### Event-Driven Processing

The API is completely decoupled from evaluation logic through Amazon SQS, allowing uploads to remain responsive regardless of processing workload.

### Containerized Worker

The evaluation worker is packaged and deployed using Docker, ensuring a consistent runtime environment and simplified deployment.

### Reliable Message Processing

Messages are removed from SQS only after successful evaluation and database insertion, reducing the risk of data loss.

### Duplicate Detection

The worker prevents duplicate processing by checking whether a file has already been evaluated before inserting results.

### Persistent Storage

Evaluation results are stored in PostgreSQL, providing a production-grade relational database instead of file-based storage.

### Fault Tolerance

Worker exceptions are caught and logged, allowing the service to continue processing future jobs.

### Monitoring and Observability

The worker exposes Prometheus-compatible metrics for throughput, latency, and error tracking, enabling operational visibility into the evaluation pipeline.

---

## Project Structure

```text
mcqchecker/
│
├── answers.csv
│
├── backend/
│   ├── main.py
│   ├── database.py
│   └── ...
│
├── worker/
│   ├── evaluator.py
│   ├── worker.py
│   ├── requirements.txt
│   └── downloads/
│
├── monitoring/
│   └── prometheus.yml
│
├── Dockerfile.worker
│
└── README.md
```

---

## Database Schema

Table: results

| Column   | Type    |
| -------- | ------- |
| id       | Integer |
| filename | Text    |
| score    | Integer |
| total    | Integer |

Example:

```text
1 | student1.csv | 4 | 5
2 | student2.csv | 2 | 5
3 | student5.csv | 5 | 5
```

---

## Running the API

```bash
cd backend

python -m uvicorn main:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## Running the Worker with Docker

Build the image:

```bash
docker build -f Dockerfile.worker -t mcq-worker .
```

Run the worker:

```bash
docker run --rm \
  -v ~/.aws:/root/.aws:ro \
  mcq-worker
```

---

## Monitoring

The worker exposes Prometheus-compatible metrics through an HTTP metrics endpoint.

Tracked metrics include:

* Total papers processed
* Worker error count
* Paper processing latency

Example metrics:

```text
papers_processed_total
worker_errors_total
paper_processing_seconds
```

These metrics can be scraped by Prometheus for operational monitoring and performance analysis.

---

## Viewing Results

Connect to PostgreSQL:

```bash
psql -h localhost -U mcquser -d mcqdb
```

Query results:

```sql
SELECT * FROM results;
```

---

## Learning Outcomes

This project demonstrates:

* REST API development with FastAPI
* Cloud object storage using Amazon S3
* Asynchronous messaging using Amazon SQS
* Background job processing on Amazon EC2
* Containerization using Docker
* PostgreSQL database administration
* SQLAlchemy integration
* Event-driven architecture design
* AWS IAM credential management
* Fault-tolerant worker design
* Linux server administration
* Application monitoring with Prometheus metrics
* Basic observability and performance instrumentation

---

## Future Improvements

* Deploy a full Prometheus + Grafana monitoring stack
* Dockerize the FastAPI service
* Deploy the API directly on EC2
* Support multiple worker instances
* Implement EC2 Auto Scaling based on queue depth
* Add authentication and role-based access control
* Support negative marking and custom scoring schemes
* Migrate PostgreSQL to Amazon RDS
