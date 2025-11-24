from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from redis import Redis
from rq import Queue
from uuid import uuid4
import json
from tasks import process_task, REDIS_URL, QUEUE_NAME

app = FastAPI(title='Distributed Task Queue')

redis_conn = Redis.from_url(REDIS_URL)
q = Queue(name=QUEUE_NAME, connection=redis_conn)

class JobRequest(BaseModel):
    type: str
    data: dict

@app.post('/jobs')
def submit_job(req: JobRequest):
    job_id = str(uuid4())
    # enqueue a job; job meta includes job_id for tracking
    job = q.enqueue(process_task, req.type, req.data, job_id, job_timeout=300)
    return {'job_id': job_id, 'rq_id': job.get_id(), 'status': 'queued'}

@app.get('/jobs/{job_id}')
def get_status(job_id: str):
    # scan queue for job matching meta job_id (simple approach)
    # In production, store mapping in Redis for O(1) lookup
    # We'll attempt to fetch from Redis by scanning job keys in RQ
    from rq.job import Job
    try:
        # naive: try to find job by RQ id stored in a redis hash 'job_map:{job_id}'
        rkey = f'job_map:{job_id}'
        if redis_conn.exists(rkey):
            rq_id = redis_conn.get(rkey).decode()
            job = Job.fetch(rq_id, connection=redis_conn)
            return {'job_id': job_id, 'status': job.get_status(), 'result': job.result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    raise HTTPException(status_code=404, detail='job not found')
