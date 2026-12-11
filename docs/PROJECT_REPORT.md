\# DATA-430 Final Project Report

\## Envoy API Gateway and Sidecar Architecture



\*\*Course:\*\* DATA-430 – Data Engineering Practicum  

\*\*Project:\*\* Envoy API Gateway and Sidecar Architecture  

\*\*Student:\*\* Namita Avinash Utekar  

\*\*Date:\*\* December 2026



\---



\# 1. Introduction



\## 1.1 Problem Statement



Modern applications often use multiple backend services to process requests and access data. When an application has multiple services, it is important to manage communication between clients and backend systems. It is also important to monitor service health and handle failures.



An API Gateway provides a central entry point for client requests. A sidecar proxy works alongside a backend service and manages communication between the service and other components.



The purpose of this project was to build an Envoy API Gateway and Sidecar Architecture. The system uses Envoy Proxy to manage incoming requests, distribute traffic between backend instances, and monitor service health.



\## 1.2 Project Goals



The main goals of this project were:



\- Build an API Gateway using Envoy Proxy.

\- Create two backend service instances using FastAPI.

\- Configure an Envoy sidecar for each backend instance.

\- Connect the backend services to PostgreSQL and Apache Spark.

\- Implement load balancing between backend instances.

\- Configure health checks, retries, timeouts, circuit breakers, and rate limiting.

\- Monitor requests using Envoy admin interfaces and access logs.

\- Test the system under normal and failure conditions.



\## 1.3 Project Scope



The project uses the existing PostgreSQL database and Apache Spark cluster from earlier coursework. The backend application provides REST API endpoints to access database information and submit Spark jobs.



The project uses static YAML configuration files for Envoy. Docker Compose is used to run the backend services, sidecars, and Gateway.



Authentication, HTTPS, Kubernetes, and dynamic configuration were outside the scope of this project.



\---



\# 2. Architecture



\## 2.1 System Architecture Overview



The architecture contains a client, one Envoy API Gateway, two Envoy sidecars, two FastAPI backend instances, PostgreSQL, and Apache Spark.



The Gateway receives requests from clients and forwards them to one of the sidecars. Each sidecar communicates with its assigned backend service.



The backend services use PostgreSQL to access stored data and Apache Spark to process data.



\### Architecture Diagram



```text

&#x20;                   CLIENT

&#x20;                      |

&#x20;                      | HTTP :10000

&#x20;                      |

&#x20;              +------------------+

&#x20;              |   ENVOY GATEWAY  |

&#x20;              |     Port 10000  |

&#x20;              |    Admin :9901  |

&#x20;              +------------------+

&#x20;                      |

&#x20;                Load Balancing

&#x20;                 /          \\

&#x20;                /            \\

&#x20;      +----------------+  +----------------+

&#x20;      |   SIDECAR 1    |  |   SIDECAR 2    |

&#x20;      |   Port 15001   |  |   Port 15002   |

&#x20;      |   Admin :9902  |  |   Admin :9903  |

&#x20;      +----------------+  +----------------+

&#x20;              |                    |

&#x20;              |                    |

&#x20;      +----------------+  +----------------+

&#x20;      |   BACKEND 1    |  |   BACKEND 2    |

&#x20;      |   FastAPI      |  |   FastAPI      |

&#x20;      |   Port 8000    |  |   Port 8000    |

&#x20;      +----------------+  +----------------+

&#x20;                \\              /

&#x20;                 \\            /

&#x20;             +--------------------+

&#x20;             |  PostgreSQL 16     |

&#x20;             |  Apache Spark 3.5.3|

&#x20;             +--------------------+

```



The backend services run in separate Docker containers. They share the existing Project 2 Docker network, which allows them to communicate with PostgreSQL and Spark.



\## 2.2 Component Responsibilities



\*\*Envoy Gateway\*\*



The Gateway is the main entry point for client requests. It listens on port 10000 and forwards requests to the sidecar proxies. It also provides load balancing, health checking, retries, timeouts, circuit breakers, and rate limiting.



\*\*Envoy Sidecar 1\*\*



Sidecar 1 listens on port 15001 and forwards requests to Backend 1. Its admin interface is available on port 9902.



\*\*Envoy Sidecar 2\*\*



Sidecar 2 listens on port 15002 and forwards requests to Backend 2. Its admin interface is available on port 9903.



\*\*FastAPI Backend Services\*\*



The two backend instances provide REST API endpoints. They connect to PostgreSQL and Apache Spark and include an instance identifier in their response headers.



\*\*PostgreSQL\*\*



PostgreSQL stores the data used by the backend API.



\*\*Apache Spark\*\*



Apache Spark is used to execute data processing jobs submitted through the backend API.



\## 2.3 Port Configuration



| Component | Port | Purpose |

|---|---:|---|

| Envoy Gateway | 10000 | Client requests |

| Gateway Admin | 9901 | Monitoring and statistics |

| Sidecar 1 | 15001 | Backend 1 proxy |

| Sidecar 1 Admin | 9902 | Sidecar monitoring |

| Sidecar 2 | 15002 | Backend 2 proxy |

| Sidecar 2 Admin | 9903 | Sidecar monitoring |

| Backend services | 8000 | Internal FastAPI service port |



The backend services are not published directly to host ports. They are accessible to the sidecars through the Docker network.



\## 2.4 Technology Choices



The following technologies were used:



\- \*\*Python 3.12:\*\* Backend programming language.

\- \*\*FastAPI:\*\* REST API framework.

\- \*\*Uvicorn:\*\* Runs the FastAPI application.

\- \*\*asyncpg:\*\* Provides asynchronous PostgreSQL connections.

\- \*\*PostgreSQL 16:\*\* Database management system.

\- \*\*Apache Spark 3.5.3:\*\* Distributed data processing.

\- \*\*Envoy Proxy 1.31:\*\* API Gateway and sidecar proxies.

\- \*\*Docker and Docker Compose:\*\* Container management.

\- \*\*PowerShell:\*\* Running commands and testing on Windows.



These technologies were selected to reuse the existing database and Spark infrastructure and to demonstrate how Envoy manages communication between backend services.



\---



\# 3. Implementation



\## 3.1 Backend Development



The backend was developed using FastAPI. It provides REST endpoints to access database information, execute read-only SQL queries, and submit Spark jobs.



The application uses asyncpg to create a PostgreSQL connection pool. It uses PySpark to connect to the existing Spark cluster.



The following endpoints were implemented:



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/health` | Checks backend health |

| GET | `/api/tables` | Lists database tables |

| GET | `/api/tables/{name}/schema` | Returns table schema |

| POST | `/api/query` | Executes read-only SQL queries |

| POST | `/api/spark/jobs` | Submits a Spark job |

| GET | `/api/spark/jobs/{id}` | Checks Spark job status |

| GET | `/api/slow` | Tests slow responses |

| GET | `/api/fail` | Tests intentional failures |



The query endpoint accepts SELECT statements and rejects DELETE statements and other unsupported queries with a client error.



The backend also includes an `X-Backend-Instance` response header. This header identifies which backend instance handled a request.



\## 3.2 Docker Compose Configuration



Docker Compose was used to run the five main project containers:



1\. Backend 1

2\. Backend 2

3\. Sidecar 1

4\. Sidecar 2

5\. Envoy Gateway



The containers were connected to the existing Project 2 Docker network. This allowed the project to reuse the existing PostgreSQL and Spark services without creating new database or Spark infrastructure.



The backend containers use the existing environment configuration for database credentials. Sensitive credentials are not included in the project documentation.



\## 3.3 Envoy Gateway Configuration



The Gateway configuration is stored in `envoy/gateway.yaml`.



The Gateway includes a listener on port 10000 and an HTTP connection manager. Its upstream cluster contains both sidecar endpoints.



The Gateway uses round-robin load balancing to distribute requests between the two sidecars.



The configuration includes:



\- Active HTTP health checks.

\- Retry policies for server failures and connection failures.

\- Per-try and route timeouts.

\- Circuit breakers to control concurrent requests.

\- Local rate limiting using a token bucket.

\- JSON access logs.

\- Admin interface on port 9901.



The Gateway does not communicate directly with the backend application ports. It sends requests through the sidecar proxies.



\## 3.4 Sidecar Configuration



Two static YAML files were created:



\- `envoy/sidecar-1.yaml`

\- `envoy/sidecar-2.yaml`



Sidecar 1 forwards requests to Backend 1. Sidecar 2 forwards requests to Backend 2.



Each sidecar has its own listener and admin interface. This allows the two backend instances to be monitored separately.



The sidecar pattern adds an additional proxy between the Gateway and the application. It provides a consistent place to manage service communication and observe requests.



\## 3.5 Monitoring and Observability



Envoy provides admin endpoints to monitor the system.



The following Gateway endpoints were accessed during testing:



| Endpoint | Purpose |

|---|---|

| `/server\_info` | Shows Envoy server information |

| `/listeners` | Shows active listeners |

| `/clusters` | Shows upstream cluster health |

| `/stats?filter=upstream\_rq` | Shows upstream request statistics |

| `/config\_dump` | Shows the active Envoy configuration |



JSON access logging was also configured. The Gateway logs include the request method, path, response code, response flags, upstream host, duration, and backend instance.



The admin interfaces are intended for local monitoring and should not be exposed publicly because they do not have authentication enabled.



\---



\# 4. Results and Validation



\## 4.1 Backend API Results



The backend endpoints were tested successfully.



The `/health` endpoint returned a healthy response. The tables endpoint returned database table information, and the schema endpoint returned column information.



A SELECT query returned database records. A DELETE query was rejected with HTTP 400, confirming that the query endpoint does not allow that operation.



A Spark job was also submitted successfully. The job processed the numbers 1, 2, 3, 4, and 5 and returned a result of 15.



The slow and failure endpoints were tested to generate responses for Envoy reliability testing.



\## 4.2 Gateway and Sidecar Validation



The following requests were tested:



\- Gateway health: `http://localhost:10000/health`

\- Sidecar 1 health: `http://localhost:15001/health`

\- Sidecar 2 health: `http://localhost:15002/health`



All three endpoints returned healthy responses during normal operation.



The Gateway configuration was validated using Envoy's configuration validation command. The result was:



```text

configuration '/etc/envoy/envoy.yaml' OK

```



The configuration also showed the local rate-limiting filter in the active configuration dump.



\## 4.3 Load Balancing Results



A light load test was performed with four sequential requests through the Gateway.



| Measurement | Result |

|---|---:|

| Total requests | 4 |

| Successful requests | 4 |

| Failed requests | 0 |

| Backend 1 requests | 2 |

| Backend 2 requests | 2 |



All four requests returned HTTP 200.



The `X-Backend-Instance` response header identified which backend handled each request. Two requests reached Backend 1, and two requests reached Backend 2.



This test demonstrated that the Gateway distributed traffic between both backend instances.



\## 4.4 Failure Recovery and Health Checks



Backend 1 was stopped to test how the Gateway handles an unavailable backend.



Initially, Sidecar 1 could not reach its backend and returned an unavailable response. The Gateway health checks detected that Sidecar 1 was unhealthy.



The cluster status later showed:



```text

sidecar1: failed\_active\_hc

sidecar2: healthy

```



After the health check detected the failure, six requests were sent through the Gateway. All six returned HTTP 200 through Backend 2.



Backend 1 was then restarted. Sidecar 1 returned to a healthy state, and the Gateway eventually showed both sidecars as healthy.



This test demonstrated automatic health monitoring and traffic failover.



\## 4.5 Rate Limiting Results



The Gateway was configured with a local token bucket rate limiter.



During the rate-limiting test, ten requests were sent through the Gateway.



| HTTP Response | Number of Requests |

|---|---:|

| HTTP 200 | 6 |

| HTTP 429 | 4 |

| Total | 10 |



The HTTP 429 responses indicated that the rate limiter rejected additional requests.



This demonstrated that Envoy can control incoming request traffic.



\## 4.6 Retry Testing



The failure endpoint was used to generate an intentional HTTP 500 response.



The Gateway retry statistics showed:



| Statistic | Result |

|---|---:|

| Upstream retries | 2 |

| Retry backoff exponential | 2 |

| Retry limit exceeded | 1 |

| Retry overflow | 0 |

| Retry success | 0 |



The final request returned HTTP 500 after the configured retry attempts.



This test demonstrated that the Gateway attempted to retry a failed upstream request.



\## 4.7 Timeout Testing



The slow endpoint was used to test the Gateway timeout configuration.



A request was sent to:



```text

/api/slow?seconds=15

```



The request returned HTTP 504 because it exceeded the configured per-try timeout.



The Gateway timeout statistic increased by one:



```text

cluster.sidecar\_cluster.upstream\_rq\_timeout: 1

```



This demonstrated that Envoy can stop waiting for a request when its configured timeout is exceeded.



\## 4.8 Circuit Breaker Testing



A concurrent load test was performed using 20 requests and 10 workers.



The results were:



| HTTP Response | Number of Requests |

|---|---:|

| HTTP 200 | 1 |

| HTTP 429 | 15 |

| HTTP 503 | 4 |

| Total | 20 |



The Gateway statistics showed upstream overflow activity:



```text

upstream\_cx\_overflow: 1

upstream\_rq\_pending\_overflow: 4

upstream\_rq\_retry\_overflow: 0

```



The pending-request overflow occurred when the configured circuit breaker limits were reached.



The test demonstrated that Envoy can limit concurrent upstream requests and reject requests when the configured limits are exceeded.



\## 4.9 Access Logging Results



JSON access logging was configured on the Gateway.



A successful request produced log entries containing information such as:



```json

{

&#x20; "method": "GET",

&#x20; "path": "/health",

&#x20; "response\_code": 200,

&#x20; "response\_flags": "-",

&#x20; "upstream\_host": "172.19.0.8:15001",

&#x20; "duration\_ms": 5,

&#x20; "backend\_instance": "backend-1"

}

```



Another request showed Backend 2 as the responding instance.



These logs demonstrate how the Gateway records the selected upstream host, response status, request duration, and backend identity.



The Gateway access logs were saved in:



`evidence/access-logs/gateway-access-logs.json`



The evidence directory also contains the Gateway configuration dump, cluster information, server information, listener information, health recovery, rate-limit results, retry results, timeout results, and circuit breaker results.



\## 4.10 Load Test Comparison



The four-request light load test demonstrated successful traffic distribution across two backend instances.



A comparable one-instance baseline load test has not yet been recorded. Therefore, a performance comparison between one backend and two backends is not included in this report.



The high-concurrency test was used to examine rate limiting and circuit breaker behavior. It was not treated as a direct performance comparison.



\---



\# 5. Testing



\## 5.1 Testing Approach



Testing was performed using PowerShell, Python, HTTP requests, Docker commands, and Envoy admin endpoints.



The tests focused on checking backend functionality, Gateway routing, load balancing, health checks, and failure handling.



Both normal requests and intentionally failed requests were tested.



\## 5.2 Automated Testing



A Python automated test file was created:



`tests/test\_gateway.py`



The file uses Python's built-in `unittest` framework.



Two automated tests were implemented:



| Automated Test | Result |

|---|---|

| Gateway health test | PASS |

| Backend identification test | PASS |



The final test output was:



```text

test\_gateway\_backend\_instance ... ok

test\_gateway\_health ... ok



Ran 2 tests



OK

```



Both tests passed successfully.



The output was saved in:



`evidence/clusters-output/automated-test-results.txt`



\## 5.3 Additional Testing



Additional testing included:



\- PostgreSQL table and schema access.

\- SELECT query validation.

\- Rejection of unsupported SQL operations.

\- Spark job execution.

\- Gateway and sidecar health checks.

\- Round-robin load balancing.

\- Backend failure and recovery.

\- Rate limiting.

\- Retry handling.

\- Timeout handling.

\- Circuit breaker overflow.



The tests helped confirm that the major backend and Envoy features were working.



\---



\# 6. Challenges and Resolutions



Several technical challenges were encountered during implementation and testing.



\## 6.1 Docker Network Configuration



The project needed to connect to the existing PostgreSQL and Spark containers from Project 2.



The services were running in a separate Docker Compose environment. The project containers initially needed to be connected to the correct existing network.



The issue was resolved by using the existing Project 2 Docker network in the new Docker Compose configuration.



This allowed the project to reuse the existing database and Spark infrastructure.



\## 6.2 Backend Database Connection



The backend needed the correct PostgreSQL host, port, database name, username, and password.



The existing Project 2 environment file was reused for database credentials. The backend containers were configured to use the PostgreSQL service through the shared Docker network.



\## 6.3 Envoy Configuration



The Gateway YAML configuration required careful attention to indentation and filter placement.



One issue was that the rate-limiting filter was not initially visible in the active configuration dump. The configuration was corrected, and the Gateway was restarted.



The active configuration dump later confirmed that the rate-limiting filter was loaded.



\## 6.4 Health Check Behavior



During failure testing, the Gateway initially continued sending requests to an unhealthy sidecar while the health check was detecting the problem.



The health check configuration was added and tested again. After the health check detected the failure, the Gateway marked the sidecar unhealthy and directed requests to the healthy backend.



The recovery test also confirmed that the restarted backend could return to a healthy state.



\## 6.5 Rate Limiting and Concurrent Requests



During the concurrent load test, some requests returned HTTP 429 and HTTP 503.



The Gateway statistics showed pending-request overflow. This helped identify that the configured rate limiter and circuit breaker were controlling the traffic.



The results were saved as evidence rather than treating the rejected requests as successful responses.



\## 6.6 PowerShell Test Output



When saving Python test results using PowerShell, the output initially included PowerShell error formatting.



The issue was resolved by using the Windows command processor to redirect the Python output directly to the evidence file.



The final file contained clean test results showing two successful tests.



\---



\# 7. Lessons Learned



This project provided practical experience with API Gateway and sidecar architecture.



One important lesson was understanding the difference between an API Gateway and a sidecar proxy. The Gateway provides a central entry point for requests, while sidecars manage communication with individual backend instances.



I also learned how Envoy uses listeners, routes, clusters, and filters to manage traffic.



Another important lesson was the value of health checks. When a backend became unavailable, the Gateway could detect the unhealthy sidecar and send requests to the healthy instance.



The retry, timeout, circuit breaker, and rate-limiting tests showed how a proxy can help manage failures and control traffic without adding all of that logic to the backend application.



The `X-Backend-Instance` header was useful for understanding load balancing because it showed which backend handled each request.



The Envoy admin interface and JSON access logs were also helpful when diagnosing problems. They provided information about upstream hosts, response codes, health status, and request statistics.



If I were to improve the project further, I would add more automated tests, capture access logs from both sidecars, and run additional load tests under different configurations.



Overall, the project improved my understanding of distributed application communication, container networking, API routing, and service monitoring.



\---



\# 8. References and Appendices



\## 8.1 References



1\. Franklin University. (2026). \*DATA-430 Envoy API Gateway and Sidecar Project Specification\*. Course project document.



2\. Envoy Proxy. (n.d.). \*Envoy documentation\*. https://www.envoyproxy.io/docs/envoy/latest/



3\. FastAPI. (n.d.). \*FastAPI documentation\*. https://fastapi.tiangolo.com/



4\. Docker. (n.d.). \*Docker Compose documentation\*. https://docs.docker.com/compose/



5\. Apache Spark. (n.d.). \*Apache Spark documentation\*. https://spark.apache.org/docs/latest/



6\. PostgreSQL Global Development Group. (n.d.). \*PostgreSQL documentation\*. https://www.postgresql.org/docs/



\## 8.2 Project Evidence



The following project evidence files are included in the repository:



\*\*Access Logs\*\*

\- `evidence/access-logs/gateway-access-logs.json`



\*\*Gateway Configuration and Monitoring\*\*

\- `evidence/clusters-output/envoy-validation.txt`

\- `evidence/clusters-output/gateway-config-dump.json`

\- `evidence/clusters-output/gateway-clusters.txt`

\- `evidence/clusters-output/gateway-server-info.json`

\- `evidence/clusters-output/gateway-listeners.txt`

\- `evidence/clusters-output/gateway-request-stats.txt`



\*\*Health and Failure Testing\*\*

\- `evidence/clusters-output/health-check-stats.txt`

\- `evidence/clusters-output/gateway-health-recovery.txt`

\- `evidence/clusters-output/failover-test.txt`



\*\*Traffic Management Testing\*\*

\- `evidence/clusters-output/rate-limit-test.txt`

\- `evidence/clusters-output/retry-test.txt`

\- `evidence/clusters-output/timeout-test.txt`

\- `evidence/clusters-output/circuit-breaker-test.txt`



\*\*Automated Testing\*\*

\- `evidence/clusters-output/automated-test-results.txt`



\*\*Load Testing\*\*

\- `load/results/light-load-test-results.json`

\- `load/results/light-load-test-summary.txt`

\- `load/results/load-test-results.json`



\## 8.3 Additional Validation Notes



The project was implemented using separate Docker containers for the backend and sidecar services. Backend ports were not published directly to the host. The current configuration uses Docker network communication between sidecars and backends.



The original specification describes a sidecar sharing the backend's network namespace and the application binding to loopback. This implementation uses separate containers and internal Docker networking instead. Therefore, the exact loopback-binding proof described in the specification has not been demonstrated.



The Gateway and both sidecar configuration files were validated successfully using Envoy's configuration validation command. All three configurations passed validation on December 8, 2026. The validation results were saved in evidence/clusters-output/envoy-validation.txt.



A successful request was captured in the Gateway JSON access logs. Separate matching log excerpts from the Gateway and both sidecars should be added if available to complete the full request walkthrough.



The report should be updated if additional tests or evidence are collected before submission.


## 8.4 Additional Evidence and Final Validation Update (December 11, 2026)

Additional observability and Spark validation were completed after the initial report was prepared.

**Sidecar access logging:** JSON access logs were captured from both Envoy sidecars. The files are:
- `evidence/access-logs/sidecar-1-access-logs.txt`
- `evidence/access-logs/sidecar-2-access-logs.txt`

**Gateway-to-sidecar traffic walkthrough:** A successful GET request to `/api/tables` was traced through the Gateway and Sidecar 2. The Gateway log identified Sidecar 2 as its upstream, and the Sidecar 2 log identified Backend 2 as its upstream. Both entries recorded HTTP 200 and identified `backend-2`. The matching log excerpts are saved in:
- `evidence/access-logs/traffic-walkthrough.txt`

**Spark worker recovery:** During final validation, the Spark Master showed zero registered workers, and the submitted Spark application remained in the WAITING state. The existing Project 2 Spark worker container was restarted without rebuilding the cluster or deleting database data. The Master subsequently reported one active worker with two CPU cores and 2,048 MB of memory.

**Spark job result:** The previously submitted job completed successfully. Job ID `08e7da74-44a9-491f-9b8a-3855b536ffe8` returned `completed` with a result of `sum = 15`. A Gateway status request also successfully returned this result. The observation is recorded in `evidence/spark-job-gateway-test.json`.

**Gateway job-state limitation:** A later request for the same job ID through the Gateway returned `Job not found`. This is consistent with the current implementation storing job records separately in each backend's in-memory job dictionary. Because Gateway load balancing can route a status request to a different backend than the one that received the submission, job status lookup is not consistently available across backend instances. This limitation remains unresolved and should be considered when evaluating the Spark job status endpoint.

These additional tests improve the project's observability evidence and demonstrate successful Spark recovery and execution. They do not change the previously documented limitations concerning the separate backend/sidecar network namespaces or the missing one-instance versus two-instance performance comparison.

