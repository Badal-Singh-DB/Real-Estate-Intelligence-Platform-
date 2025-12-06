
# Real Estate Intelligence Platform (Demo)

This project is a **small, working demo** of the microservices-based ML platform you described in your resume.

> Architected microservices-based ML platform with RESTful APIs and gRPC using Java Spring Boot and Python FastAPI, 
> serving predictions with low latency. Built a real-time data processing pipeline with Apache Kafka streaming, Redis
> caching, and PostgreSQL storage. Deployed on Kubernetes using Docker containers and implemented CI/CD with GitHub Actions.

The goal of this repo is to give you something that:
- **Actually runs end‑to‑end on your laptop** using Docker.
- Is **easy to understand** and explain in interviews.
- Can be **extended** into a more production-like system later.

---

## 1. High-Level Architecture (Simple Explanation)

Think of it as three main pieces:

1. **Prediction Service (Python + FastAPI)**
   - Exposes `/predict` endpoint.
   - Pretends to be an ML model that predicts house prices.
   - Containerized with Docker.

2. **Gateway Service (Java + Spring Boot)**
   - Public-facing REST API for clients: `/api/real-estate/predict`.
   - For this demo, it simply forwards requests to the Python service using REST.
   - In a real system, this would call the Python service via **gRPC**.

3. **Data Pipeline (Kafka, Postgres, Redis)**
   - Kafka **producer** sends fake property listing events.
   - Kafka **consumer** receives them (placeholder for writing to Postgres / Redis).
   - This shows how real‑time event streaming would plug into the platform.

Everything is wired together with **Docker Compose** for local development, and there are **Kubernetes manifests** to show how you’d deploy the same services to a cluster.

---

## 2. What You Need Installed

To run everything the easiest way, you only need:

- **Docker** and **Docker Compose**
  - Windows: Docker Desktop
  - Linux/Mac: Docker Engine + docker-compose (or just `docker compose` with newer versions)

Optional (only if you want to run services without Docker):

- **Python 3.11+** for the prediction service
- **Java 21 + Maven** for the gateway service
- **Kafka, Postgres, Redis** installed locally (but this is more work, so Docker is recommended).

---

## 3. How to Run the Whole System (Docker Compose)

From the root folder (`real-estate-intelligence-platform`):

```bash
# 1. Build and start all containers
docker compose up --build
```

Docker Compose will start:

- `postgres` on port **5432**
- `redis` on port **6379**
- `zookeeper` and `kafka` on default ports
- `prediction-service` (FastAPI) on port **8000**
- `gateway-service` (Spring Boot) on port **8080**

> ✅ Wait until you see logs that say Spring Boot and FastAPI have started successfully.

To stop everything:

```bash
docker compose down
```

---

## 4. Testing the Prediction API

### Option A: Call the Python Prediction Service Directly

Open:  
`http://localhost:8000/docs`

You’ll see the auto-generated Swagger UI from FastAPI.

Try the `POST /predict` endpoint with JSON like:

```json
{
  "area_sqft": 1200,
  "bhk": 3,
  "bathrooms": 2,
  "location_score": 8.5,
  "age_years": 5,
  "city": "Bangalore"
}
```

Or using `curl`:

```bash
curl -X POST "http://localhost:8000/predict"   -H "Content-Type: application/json"   -d '{
        "area_sqft": 1200,
        "bhk": 3,
        "bathrooms": 2,
        "location_score": 8.5,
        "age_years": 5
      }'
```

You should get a response like:

```json
{
  "price_lakhs": 86.4,
  "model_version": "v0.1-demo",
  "latency_ms": 0.12
}
```

### Option B: Call via the Java Gateway Service

Send a request to the Spring Boot gateway:

```bash
curl -X POST "http://localhost:8080/api/real-estate/predict"   -H "Content-Type: application/json"   -d '{
        "area_sqft": 1200,
        "bhk": 3,
        "bathrooms": 2,
        "location_score": 8.5,
        "age_years": 5
      }'
```

The gateway simply forwards the JSON to the Python service and returns the same response.

---

## 5. Data Pipeline (Kafka Demo)

The **data-pipeline** service is intentionally simple, to keep the project light and readable.

Inside `services/data-pipeline` you’ll find:

- `producer.py` – sends random property events to Kafka topic `property_events`.
- `consumer.py` – listens on `property_events` and prints events.

### Running the Producer and Consumer (manually)

Make sure Kafka is running via `docker compose up`. Then, from inside the container or your own Python environment (with `kafka-python` installed):

```bash
# In one terminal: start the consumer
python services/data-pipeline/consumer.py

# In another terminal: start the producer
python services/data-pipeline/producer.py
```

You’ll see events like:

```text
Sent: {'area_sqft': 1450, 'bhk': 3, 'bathrooms': 2, ...}
Received event: {...}
```

In a real project, this is where you would:
- Write events into **PostgreSQL/MongoDB**,
- Cache hot data in **Redis**,
- Trigger async workflows, etc.

---

## 6. Kubernetes Manifests (Optional)

In the `k8s/` folder you have basic YAMLs:

- `prediction-service.yaml`
- `gateway-service.yaml`

These show a simple pattern:

- **Deployment** with replicas = 2 (for scaling & availability).
- **Service** of type `ClusterIP` or `LoadBalancer`.

To use them, you would:

```bash
kubectl apply -f k8s/prediction-service.yaml
kubectl apply -f k8s/gateway-service.yaml
```

Before doing this, build and push container images to Docker Hub and update:

```yaml
image: your-dockerhub-username/prediction-service:latest
image: your-dockerhub-username/gateway-service:latest
```

---

## 7. CI/CD with GitHub Actions

In `.github/workflows/ci.yml` you’ll find a simple CI pipeline that:

1. Checks out the repo.
2. Sets up **Python** and installs FastAPI requirements.
3. Sets up **Java** and builds the Spring Boot app with Maven.

You can extend this to:

- Run unit tests (pytest / JUnit),
- Build Docker images,
- Push to a registry,
- Auto-deploy to a Kubernetes cluster.

---

## 8. Demo UI Screenshot

A simple mock dashboard image is included:

- `real-estate-ui-demo.png`

It shows:

- Property input data,
- Predicted price,
- Recent streamed requests,
- System health summary.

This is just for **presentation / portfolio** purposes – you can show it in slides or your resume portfolio.

---

## 9. What YOU Need To Do

To make this project “work properly” on your machine, you mainly need to:

1. **Install Docker & Docker Compose**  
2. **Clone or unzip this project.**
3. From the project root, run:  
   ```bash
   docker compose up --build
   ```
4. Test the APIs using:
   - FastAPI docs at `http://localhost:8000/docs`
   - Gateway endpoint at `http://localhost:8080/api/real-estate/predict`

That’s it. No extra manual setup is required for databases, Kafka, or Redis – Docker Compose takes care of all of that in this demo.

If you later want to **customize** the project, good places to start:

- Replace the simple Python “model” with a real trained model (scikit‑learn, XGBoost, etc.).
- Implement actual Postgres writes in `consumer.py`.
- Replace REST call between Java → Python with a real **gRPC** client/server.
- Add proper unit tests and more CI checks.

---

## 10. Folder Structure

```text
real-estate-intelligence-platform/
├── README.md
├── docker-compose.yml
├── real-estate-ui-demo.png
├── services
│   ├── prediction-service       # FastAPI ML microservice
│   ├── gateway-service          # Spring Boot gateway
│   └── data-pipeline            # Kafka producer/consumer
├── k8s                          # Kubernetes manifests
└── .github/workflows            # CI pipeline (GitHub Actions)
```

If you get stuck running anything, you can copy‑paste the error message and debug step‑by‑step.
