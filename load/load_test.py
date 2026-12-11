import concurrent.futures
import urllib.request
import urllib.error
import time
import json
from collections import Counter

URL = "http://localhost:10000/health"
TOTAL_REQUESTS = 20
WORKERS = 10

def send_request(number):
    start = time.perf_counter()
    try:
        request = urllib.request.Request(URL)
        with urllib.request.urlopen(request, timeout=15) as response:
            status = response.status
            backend = response.headers.get("X-Backend-Instance", "unknown")
    except urllib.error.HTTPError as error:
        status = error.code
        backend = "not available"
    except Exception as error:
        status = "ERROR"
        backend = str(error)

    duration = (time.perf_counter() - start) * 1000
    return {
        "request": number,
        "status": status,
        "backend": backend,
        "duration_ms": round(duration, 2)
    }

start_time = time.perf_counter()

with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as executor:
    results = list(executor.map(send_request, range(1, TOTAL_REQUESTS + 1)))

total_time = time.perf_counter() - start_time
statuses = Counter(str(r["status"]) for r in results)
backends = Counter(r["backend"] for r in results)
average_time = sum(r["duration_ms"] for r in results) / len(results)

report = {
    "total_requests": TOTAL_REQUESTS,
    "workers": WORKERS,
    "total_time_seconds": round(total_time, 2),
    "average_response_ms": round(average_time, 2),
    "status_counts": dict(statuses),
    "backend_counts": dict(backends),
    "requests": results
}

output = json.dumps(report, indent=2)

print(output)

with open("load/results/load-test-results.json", "w") as file:
    file.write(output)

print("\nResults saved to load/results/load-test-results.json")
