# Distributed Task Queue (FastAPI + RQ + Redis)

Production-style sample project implementing:
- FastAPI HTTP server to submit & query jobs
- Redis + RQ worker pool to process jobs asynchronously
- Dockerfile for app and worker, plus docker-compose for local dev
- GitHub Actions CI pipeline (lint / test / build)
- Simple test and load test script

## Quickstart (local)
1. Copy `.env.example` to `.env` and adjust if needed.
2. Start services:
   ```bash
   docker-compose up --build
   ```
3. Submit a job:
   ```bash
   curl -X POST http://localhost:8000/jobs -H "Content-Type: application/json" -d '{"type":"process","data":{"value":123}}'
   ```
4. Check status:
   ```bash
   curl http://localhost:8000/jobs/<job_id>
   ```

## Project layout
- app/: FastAPI app, tasks, worker scripts
- docker-compose.yml: Redis + app + worker
- .github/: CI workflow
- tests/: simple API tests
- load_test.py: basic concurrency tester (uses httpx)

## Why this project helps you get noticed by startups like Zamp
- Demonstrates scalable background processing using queues
- Includes Docker + CI + deployment notes (production-ready patterns)
- Shows measurable performance and systems thinking in a single repo
