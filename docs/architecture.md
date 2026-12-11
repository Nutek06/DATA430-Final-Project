\# DATA-430 Final Project – System Architecture



\## 1. Project Overview



This project implements an Envoy API Gateway and Sidecar Architecture. The system uses Envoy proxies to manage incoming API requests, distribute traffic between backend services, and monitor service health.



The backend application is developed using FastAPI and connects to an existing PostgreSQL database and Apache Spark cluster.



\## 2. System Components



The system contains the following components:



\- \*\*Envoy Gateway:\*\* Receives client requests on port 10000 and routes them to the sidecar proxies.

\- \*\*Sidecar 1:\*\* Listens on port 15001 and forwards requests to Backend 1.

\- \*\*Sidecar 2:\*\* Listens on port 15002 and forwards requests to Backend 2.

\- \*\*Backend 1:\*\* Runs the FastAPI application with the instance name backend-1.

\- \*\*Backend 2:\*\* Runs a second instance of the FastAPI application with the instance name backend-2.

\- \*\*PostgreSQL:\*\* Stores project data and provides database access to the backend services.

\- \*\*Apache Spark:\*\* Processes data and executes Spark jobs.



\## 3. Request Flow



1\. A client sends an HTTP request to the Envoy Gateway.

2\. The Gateway receives the request on port 10000.

3\. The Gateway selects an available sidecar proxy.

4\. The selected sidecar forwards the request to its backend service.

5\. The backend processes the request and returns a response.

6\. The response travels through the sidecar and Gateway back to the client.



\## 4. Load Balancing and Health Checks



The Gateway uses round-robin load balancing to distribute requests between the two sidecars.



HTTP health checks monitor the availability of the sidecar services. When a sidecar becomes unhealthy, the Gateway can stop sending requests to that sidecar and use the healthy sidecar.



\## 5. Reliability and Traffic Management



The Gateway includes the following features:



\- Retry policies for failed requests.

\- Per-try timeouts and route timeouts.

\- Circuit breakers to limit concurrent requests.

\- Local rate limiting to control incoming traffic.

\- JSON access logs to record request information.



\## 6. Monitoring and Observability



Envoy admin interfaces provide information about listeners, clusters, server status, configuration, and request statistics.



The project also uses JSON access logs to record response codes, response flags, upstream hosts, request duration, and backend instance names.



\## 7. Conclusion



The architecture demonstrates how an API Gateway and sidecar proxies can improve service communication, load balancing, reliability, and monitoring in a distributed application.

