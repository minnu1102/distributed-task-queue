import time, os, json
from redis import Redis

REDIS_URL = os.getenv('REDIS_URL', 'redis://redis:6379/0')
QUEUE_NAME = os.getenv('RQ_QUEUE', 'default')
redis_conn = Redis.from_url(REDIS_URL)

def process_task(t, data, job_id):
    # Example task: CPU-bound simulation or lightweight processing
    # In real projects this could be image resizing, model inference, etc.
    start = time.time()
    # simulate work based on data content
    v = data.get('value', 1)
    # do a small CPU loop to simulate work (bounded)
    s = 0
    for i in range(100000 * (v if isinstance(v,int) and v>0 else 1)):
        s += (i % 7)
        if i % 100000 == 0 and i>0:
            # allow other processes to run
            pass
    duration = time.time() - start
    result = {'processed_value': v, 'work_units': 100000 * (v if isinstance(v,int) and v>0 else 1), 'duration_s': duration}
    # store mapping from job_id -> rq_id is handled by caller; here just return
    return result
