import os
from redis import Redis
from rq import Worker, Queue, Connection
from tasks import REDIS_URL, QUEUE_NAME

redis_conn = Redis.from_url(REDIS_URL)
listen = [QUEUE_NAME]

if __name__ == '__main__':
    with Connection(redis_conn):
        worker = Worker(map(Queue, listen))
        worker.work(with_scheduler=True)
