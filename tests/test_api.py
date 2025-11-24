import requests, os, time
BASE = os.getenv('API_URL', 'http://localhost:8000')
def test_submit_and_status():
    r = requests.post(f"{BASE}/jobs", json={'type':'process','data':{'value':1}})
    assert r.status_code == 200
    payload = r.json()
    assert 'job_id' in payload
    job_id = payload['job_id']
    # poll for completion (worker simulates short delay)
    for _ in range(15):
        r2 = requests.get(f"{BASE}/jobs/{job_id}")
        assert r2.status_code==200
        s = r2.json()
        if s.get('status') in ('finished','failed'):
            break
        time.sleep(0.5)
    assert s.get('status') == 'finished'
