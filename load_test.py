# Simple concurrent job submitter using httpx
import asyncio, httpx, time, os
URL = os.getenv('API_URL', 'http://localhost:8000/jobs')
async def submit(i):
    async with httpx.AsyncClient() as client:
        r = await client.post(URL, json={'type':'process','data':{'value':i}})
        return r.json()
async def main(n=50):
    start=time.time()
    tasks=[submit(i) for i in range(n)]
    res=await asyncio.gather(*tasks)
    print('submitted', len(res), 'in', time.time()-start)
if __name__=='__main__':
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 50
    asyncio.run(main(n))
