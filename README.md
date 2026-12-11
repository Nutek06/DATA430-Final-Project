# DATA-430 Final Project
## Envoy API Gateway and Sidecar Architecture

### 1. Project Overview

This project implements an API Gateway architecture using Envoy Proxy, FastAPI, PostgreSQL, and Apache Spark.

The purpose of this project is to provide a reliable way to access backend services through an Envoy Gateway and two Envoy sidecars.

The system demonstrates API routing, load balancing, health checks, retries, timeouts, circuit breakers, rate limiting, and monitoring.

### 2. Technologies Used

The following technologies were used to develop this project:

- Python 3.12
- FastAPI
- PostgreSQL 16
- Apache Spark 3.5.3
- Envoy Proxy
- Docker and Docker Compose
- PowerShell
- JSON

### 3. System Architecture

The project contains the following components:

- One Envoy API Gateway.
- Two Envoy sidecars.
- Two FastAPI backend instances.
- An existing PostgreSQL database.
- An existing Apache Spark cluster.

The Envoy Gateway receives incoming requests on port 10000 and distributes them between the two Envoy sidecars.

Each sidecar forwards requests to its corresponding backend service. The backend services connect to PostgreSQL and Apache Spark to perform database queries and data processing tasks.

This architecture provides load balancing, health monitoring, and better handling of backend failures.

### 4. Main Features

The main features implemented in this project include:

- API Gateway routing
- Load balancing between two backend instances
- Health checks and automatic failover
- Retry policies
- Request timeouts
- Circuit breakers
- Local rate limiting
- JSON access logging
- PostgreSQL integration
- Apache Spark job execution
- Gateway monitoring and statistics
- Backend health monitoring

### 5. API Endpoints

The FastAPI backend provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend health |
| GET | `/api/tables` | List database tables |
| GET | `/api/tables/{name}/schema` | View table schema |
| POST | `/api/query` | Execute SELECT queries |
| POST | `/api/spark/jobs` | Submit Spark jobs |
| GET | `/api/spark/jobs/{id}` | Check Spark job status |
| GET | `/api/slow?seconds=N` | Test slow requests |
| GET | `/api/fail?code=500` | Test intentional failures |

The query endpoint allows SELECT statements and rejects unsupported query operations.

### 6. Port Configuration

The following ports are used by the project:

| Component | Port |
|---|---:|
| Envoy Gateway | 10000 |
| Gateway Admin | 9901 |
| Sidecar 1 | 15001 |
| Sidecar 1 Admin | 9902 |
| Sidecar 2 | 15002 |
| Sidecar 2 Admin | 9903 |
| Backend 1 | 8000 (internal) |
| Backend 2 | 8000 (internal) |

The backend services are accessible internally through Docker networking and are not directly published to the host.

### 7. Setup and Installation

#### Prerequisites

The following software and services are required:

- Docker Desktop
- Python 3.12
- PowerShell
- Existing PostgreSQL and Apache Spark containers from Project 2
- Project 2 Docker network
- Project 2 environment configuration file

#### Starting the Project

1. Start Docker Desktop.
2. Make sure the existing Project 2 PostgreSQL and Spark containers are running.
3. Open PowerShell.
4. Navigate to the DATA-430 Final Project folder.
5. Start the project services using:

```powershell
docker compose up -d --build
```

6. Check the Gateway health endpoint:

`http://localhost:10000/health`

7. Check the Envoy Gateway administration endpoint:

`http://localhost:9901/`

#### Stopping the Project

To stop the Project 4 containers, run:

```powershell
docker compose down
```

This command does not remove the existing Project 2 containers or their database volumes.

#### Configuration and Security

The project uses environment variables for database connection settings.

The `.env.example` file provides an example of the required configuration.

Actual database passwords and sensitive credentials should not be uploaded to GitHub.

### 8. Testing and Results

Several tests were performed to verify the project functionality.

#### Backend and Database Testing

The following tests were completed:

- Backend health checks
- PostgreSQL table listing
- Database schema retrieval
- SELECT query execution
- Rejection of invalid DELETE queries
- Apache Spark job execution
- Spark job status verification

The Spark test completed successfully and returned a sum of 15.

#### Load Balancing Testing

The Gateway distributed requests between the two backend instances.

A light load test was performed using four requests.

| Measurement | Result |
|---|---:|
| Total requests | 4 |
| Successful requests | 4 |
| Failed requests | 0 |
| Backend 1 requests | 2 |
| Backend 2 requests | 2 |

All four requests returned HTTP 200.

#### Health Checks and Failover

Backend failure was tested by stopping Backend 1.

The Gateway detected the unhealthy sidecar and routed requests to Backend 2.

During the failover test:

- Backend 1 was stopped intentionally.
- Sidecar 1 became unhealthy.
- Sidecar 2 remained healthy.
- Six Gateway requests were tested.
- All six requests returned HTTP 200 through Backend 2.

Backend 1 was restarted, and health recovery was verified.

#### Rate Limiting Testing

Ten requests were sent through the Gateway.

| HTTP Status | Requests |
|---|---:|
| HTTP 200 | 6 |
| HTTP 429 | 4 |

The results confirmed that Envoy local rate limiting blocked additional requests after the token bucket limit was reached.

#### Retry Testing

The intentional failure endpoint was used to test the Gateway retry policy.

The retry statistics showed:

- Two retry attempts.
- Two exponential backoff events.
- One retry-limit-exceeded event.
- Final response: HTTP 500.

This confirmed that the retry policy was active.

#### Timeout Testing

A slow request was sent using the `/api/slow?seconds=15` endpoint.

The Gateway returned HTTP 504 Gateway Timeout.

The Envoy statistics recorded one upstream timeout.

#### Circuit Breaker Testing

A concurrent load test was performed using 20 requests and 10 workers.

The results were:

| HTTP Status | Requests |
|---|---:|
| HTTP 200 | 1 |
| HTTP 429 | 15 |
| HTTP 503 | 4 |

The Gateway overflow statistics recorded four pending-request overflows.

This demonstrated how the circuit breaker limits concurrent upstream requests.

#### JSON Access Logging

JSON access logging was configured in the Envoy Gateway.

The logs recorded:

- Request method
- Request path
- HTTP response code
- Response flags
- Upstream host
- Request duration
- Backend instance

The logs confirmed successful requests through both backend instances.

### 9. Evidence and Documentation

Project configurations, test results, and supporting evidence are organized into folders.

| Folder | Contents |
|---|---|
| `service` | FastAPI backend application and Dockerfile |
| `envoy` | Gateway and sidecar YAML configurations |
| `load` | Load-testing scripts and results |
| `evidence/access-logs` | JSON access logs |
| `evidence/clusters-output` | Gateway statistics, configuration, and test evidence |
| `tests` | Automated test files |
| `docs` | Project documentation |

The evidence includes Gateway configuration dumps, cluster information, server information, listener information, health-check statistics, failover results, rate-limit results, retry results, timeout results, and circuit-breaker results.

### 10. Conclusion

This project demonstrates how Envoy Gateway and sidecars can manage backend services through a distributed architecture.

The project successfully demonstrates API routing, load balancing, health checks, automatic failover, retries, timeouts, rate limiting, circuit breakers, and JSON access logging.

The integration with PostgreSQL and Apache Spark also demonstrates how backend services can support database queries and data processing.

Through implementation and testing, this project provided practical experience with API Gateway architecture, Docker, backend integration, service monitoring, and reliability.

Overall, the project demonstrates how Envoy Proxy can help improve the reliability, availability, and management of backend services.
## 11. Known Limitations

The following limitations were identified during final validation:

1. **Spark job status:** Job records are stored in each backend instance's in-memory dictionary. Because the Gateway distributes requests between backend instances, a job-status request may return "Job not found" when routed to a different instance.

2. **Sidecar network configuration:** The implementation uses separate Docker containers and internal Docker networking. The exact shared-network-namespace and loopback-binding requirement described in the project specification was not demonstrated.

3. **Performance comparison:** A comparable one-backend versus two-backend performance test was not completed. Therefore, the project does not claim a measured performance improvement from adding the second backend.

These limitations are documented transparently as opportunities for future improvement.

