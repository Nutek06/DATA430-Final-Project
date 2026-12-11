import urllib.request
import json
import time
from collections import Counter

URL = "http://localhost:10000/health"
TOTAL_REQUESTS = 4

results = []

for number in range(1, TOTAL_REQUESTS + 1):
    start = time.perf_counter()
    request = urllib.request.Request(URL)

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            result = {
                "request": number,
                "status": response.status,
                "backend": response.headers.get("X-Backend-Instance", "unknown"),
                "duration_ms": round((time.perf_counter() - start) * 1000, 2)
            }
    except Exception as error:
        result = {"request": number, "status": "ERROR", "backend": str(error)}

    results.append(result)
    print(result)
    time.sleep(1)

report = {
    "total_requests": TOTAL_REQUESTS,
    "status_counts": dict(Counter(str(r["status"]) for r in results)),
    "backend_counts": dict(Counter(r["backend"] for r in results)),
    "requests": results
}

with open("load/results/light-load-test-results.json", "w") as file:
    json.dump(report, file, indent=2)

print("\nResults saved to load/results/light-load-test-results.json")
