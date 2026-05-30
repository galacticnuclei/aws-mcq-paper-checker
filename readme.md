# Cloud-Based MCQ Evaluation System

## Overview

This project is a MCQ evaluation system built using Python with AWS integration. Users upload student answer sheets in CSV format through a FastAPI API. The uploaded files are stored in Amazon S3, queued for processing using Amazon SQS, evaluated asynchronously by a worker running on Amazon EC2, and the results are stored in a SQLite database.

The architecture follows an event-driven design, decoupling file uploads from evaluation tasks to improve scalability and responsiveness.

---

## Architecture


User
 ↓
FastAPI Upload API
 ↓
Amazon S3
 ↓
Amazon SQS
 ↓
EC2 Worker
 ↓
SQLite Database

### Workflow

1. User uploads a CSV answer sheet through the FastAPI endpoint.
2. FastAPI uploads the file to Amazon S3.
3. FastAPI sends a processing job to Amazon SQS.
4. An EC2-hosted worker continuously polls the queue.
5. The worker downloads the CSV from S3.
6. The worker compares answers against the answer key.
7. The worker calculates the score.
8. Results are stored in SQLite.
9. The SQS message is deleted after successful processing.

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

* SQLite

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
│   ├── check_db.py
│   └── results.db
│
├── worker/
│   ├── evaluator.py
│   ├── worker.py
│   └── downloads/
│
└── README.md
```

---

## Input Format

### Answer Key

answers.csv

```csv
qnum,ans
1,A
2,B
3,C
4,D
5,A
```

### Student Answer Sheet

```csv
qnum,ans
1,A
2,B
3,C
4,D
5,A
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

## Running the Application

### Start FastAPI

```bash
cd backend

python -m uvicorn main:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

### Start Worker on EC2

```bash
cd ~/mcqchecker/worker

python3 worker.py
```

Or run in the background:

```bash
nohup python3 worker.py > worker.log 2>&1 &
```

---

## Viewing Results

Using the helper script:

```bash
cd backend

python3 check_db.py
```

Or directly with SQLite:

```bash
sqlite3 results.db
```

```sql
SELECT * FROM results;
```

---

## Reliability Features

### Asynchronous Processing

Uploads are decoupled from evaluation through Amazon SQS, ensuring the API remains responsive even during heavy workloads.

### Error Handling

The worker catches exceptions and continues processing future jobs without crashing.

### Duplicate Protection

Before inserting a result into the database, the worker checks whether the filename has already been processed.

### Message Acknowledgement

SQS messages are deleted only after successful evaluation and database insertion.

---

## Future Improvements

* Replace SQLite with PostgreSQL or Amazon RDS.
* Add Prometheus metrics and Grafana dashboards.
* Support multiple worker instances.
* Implement EC2 Auto Scaling based on queue depth.
* Add authentication and role-based access control.
* Support negative marking and custom scoring schemes.

---

## Learning Outcomes

This project demonstrates:

* REST API development with FastAPI
* Cloud object storage using Amazon S3
* Asynchronous messaging using Amazon SQS
* Background job processing on Amazon EC2
* Database integration using SQLAlchemy
* Event-driven architecture design
* AWS IAM credential management
* Fault-tolerant worker design
