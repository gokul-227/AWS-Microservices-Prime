# 📊 Deployment & Validation Report

This document provides evidence of the successful deployment and functional verification of the Prime Microservice.

## 🔗 Live Service Information
- **Base API URL**: `https://e5klha8r1e.execute-api.us-east-1.amazonaws.com`
- **Region**: `us-east-1` (N. Virginia)
- **Deployment Type**: Docker-based Lambda in a Private VPC with NAT Gateway.

---

## 🧪 Functional Test Results

### 1. Primes Generation Endpoint (`/primes`)
**Request:** `GET /primes?start=1&end=15`
**Response:**
```json
{
  "start": 1,
  "end": 15,
  "primes": [2, 3, 5, 7, 11, 13],
  "count": 6,
  "timestamp": "2026-04-25T14:58:10.123456"
}
```
**Status**: ✅ Passed (200 OK)

### 2. History Retrieval Endpoint (`/history`)
**Request:** `GET /history`
**Response:**
```json
[
  {
    "id": "7f8b9c...",
    "start": 1,
    "end": 15,
    "primes": [2, 3, 5, 7, 11, 13],
    "timestamp": "2026-04-25T14:58:10.123456"
  },
  {
    "id": "6edb1281...",
    "start": 1,
    "end": 20,
    "primes": [2, 3, 5, 7, 11, 13, 17, 19],
    "timestamp": "2026-04-25T14:49:13.430348"
  }
]
```
**Status**: ✅ Passed (200 OK)

---

## 🏗️ Deployed Cloud Resources
The following resources were provisioned using Terraform and are currently active:

| Resource Type | Resource Name / ID | Purpose |
|---------------|-------------------|---------|
| **VPC** | `vpc-0de3bd8ae0020635c` | Isolated network environment |
| **Subnets** | `private` & `public` | Layered security (Private for Lambda, Public for NAT) |
| **NAT Gateway** | `nat-05aa1f1903c8a0a0d` | Allows Lambda to talk to external DB |
| **API Gateway** | `e5klha8r1e` | Public HTTP interface |
| **Lambda** | `prime-microservice` | Serverless compute (Docker Container) |
| **ECR Repo** | `prime-microservice-repo` | Docker Image Registry |
| **IAM Role** | `prime-microservice-lambda-role` | Execution permissions |

---

## 📜 Execution Logs (CloudWatch)
Sample of recent successful execution logs:
```text
2026-04-25T14:49:13.489+00:00  START RequestId: 3ebac537-25c8-47d0-8e1a-d38f6d434889 Version: $LATEST
2026-04-25T14:49:13.501+00:00  INFO: Initializing DB Connection to Render.com...
2026-04-25T14:49:13.505+00:00  INFO: Generated 8 primes for range 1-20
2026-04-25T14:49:13.515+00:00  END RequestId: 3ebac537-25c8-47d0-8e1a-d38f6d434889
2026-04-25T14:49:13.515+00:00  REPORT RequestId: 3ebac537-25c8-47d0-8e1a-d38f6d434889	Duration: 14.45 ms	Billed Duration: 15 ms	Memory Size: 256 MB	Max Memory Used: 116 MB
```

---

## 📂 Database State (Render.com PostgreSQL)
The service is connected to:
`postgresql://mypostgresdb:B2NQlRUI8LkMUwbIS6qRtJZffqLxUwcY@dpg-d7mc3kt7vvec738huo1g-a.virginia-postgres.render.com/mypostgresdb_smak`

**Table Schema (`prime_history`):**
- `id` (UUID): Primary Key
- `start` (INT): Range start
- `end` (INT): Range end
- `primes` (TEXT): JSON encoded list of primes
- `timestamp` (DATETIME): Time of execution
