\# DATA-430 Final Project – Testing Results



\## 1. Introduction



Testing was performed to verify the functionality, reliability, and performance of the Envoy API Gateway and Sidecar Architecture.



The tests included backend health checks, load balancing, failure recovery, rate limiting, retries, timeouts, and automated testing.



\## 2. Backend and API Testing



The FastAPI backend was tested to verify its connection to PostgreSQL and Apache Spark.



The following tests were successful:



\- Backend health endpoint returned a healthy status.

\- API tables endpoint returned database tables.

\- Table schema endpoint returned column information.

\- SELECT queries returned database records.

\- Invalid DELETE queries were rejected.

\- Spark job completed successfully with a result of 15.

\- Slow and intentional failure endpoints were tested.



\## 3. Gateway and Sidecar Testing



Requests were sent through the Envoy Gateway and both sidecar proxies.



Both sidecars successfully forwarded requests to their backend instances.



The backend identification header confirmed that requests reached backend-1 and backend-2.



\## 4. Load Balancing Testing



A light load test was performed using four requests.



Results:



\- Total requests: 4

\- Successful requests: 4

\- Failed requests: 0

\- Backend 1 requests: 2

\- Backend 2 requests: 2



All requests returned HTTP 200. This confirmed that the Gateway distributed requests across both backend instances.



\## 5. Failure Recovery and Health Checks



Backend 1 was stopped to test failure recovery.



The Gateway detected the unhealthy sidecar through health checks and directed requests to the healthy sidecar.



All six requests during the final failover verification returned HTTP 200 through Backend 2.



Backend 1 was restarted, and both sidecars returned to a healthy status.



\## 6. Rate Limiting, Retries, and Timeouts



The following tests verified Envoy traffic management features:



\- \*\*Rate limiting:\*\* Six requests returned HTTP 200, and four additional requests returned HTTP 429.

\- \*\*Retry testing:\*\* Envoy performed two retries when testing an intentional HTTP 500 failure.

\- \*\*Timeout testing:\*\* A slow request returned HTTP 504 after exceeding the configured per-try timeout.

\- \*\*Circuit breaker testing:\*\* Concurrent requests triggered upstream overflow limits, resulting in HTTP 503 responses.



\## 7. Automated Testing



Two automated tests were created using Python's unittest framework.



| Test | Result |

|---|---|

| Gateway health test | PASS |

| Backend identification test | PASS |



Total tests: 2



Failures: 0



Both automated tests completed successfully.



\## 8. Conclusion



The testing results demonstrate that the Envoy Gateway and Sidecar Architecture successfully supports backend communication, load balancing, health monitoring, and traffic management.



The system also demonstrated failure recovery, rate limiting, retry handling, and timeout behavior.

