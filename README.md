# AI-Driven Disaster Response Auto-Deployment System

A beginner-friendly **DevOps-focused academic demo project** that shows how a disaster response backend can be packaged, tested, deployed, monitored, and scaled using modern DevOps practices.

## Project Goals

This project demonstrates:
- REST API development with FastAPI
- Containerization with Docker
- Kubernetes deployment on Minikube
- Horizontal auto-scaling with HPA
- CI/CD automation with GitHub Actions
- Monitoring setup with Prometheus + Grafana
- Infrastructure as Code with Terraform
- Blue-Green deployment strategy (demo files)

## Project Structure

```text
/project-root
│
├── app/                       # FastAPI source code + tests
├── Dockerfile                 # Container build instructions
├── docker-compose.yml         # Local multi-container convenience runner
├── k8s/                       # Kubernetes manifests
├── terraform/                 # Infrastructure as Code (local simulation)
├── .github/workflows/         # CI/CD pipeline config
├── monitoring/                # Prometheus + Grafana artifacts
└── README.md                  # Setup and architecture guide
```

## Backend Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check for probes and uptime |
| POST | `/trigger-disaster` | Simulates disaster detection + event logging |
| GET | `/shelters` | Returns predefined shelters |
| POST | `/request-help` | Accepts name + pincode and returns nearest shelter |
| GET | `/sms-logs` | Lists simulated SMS logs |
| GET | `/metrics` | Returns simulated CPU and request counters |
| POST | `/simulate-load` | Simulates a sudden load spike |

## Quick Start (Local Python)

1. Create virtual environment and activate it:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r app/requirements.txt
   ```
3. Run the API:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 5000
   ```
4. Open API docs:
   - http://localhost:5000/docs

## Run with Docker

```bash
docker build -t disaster-response-api .
docker run -p 5000:5000 disaster-response-api
```

## Run with Docker Compose

```bash
docker compose up --build
```

## Basic Test Command

```bash
pytest app/tests -q
```

## Minikube Deployment Steps

1. Start Minikube:
   ```bash
   minikube start
   ```
2. Enable metrics server (needed for HPA):
   ```bash
   minikube addons enable metrics-server
   ```
3. Build and push your Docker image (replace username):
   ```bash
   docker build -t <dockerhub-username>/disaster-response-api:latest .
   docker push <dockerhub-username>/disaster-response-api:latest
   ```
4. Apply Kubernetes manifests:
   ```bash
   kubectl apply -f k8s/configmap.yaml
   kubectl apply -f k8s/deployment.yaml
   kubectl apply -f k8s/service.yaml
   kubectl apply -f k8s/autoscaler.yaml
   ```
5. Access service:
   ```bash
   minikube service disaster-response-service --url
   ```
6. Check autoscaler:
   ```bash
   kubectl get hpa
   ```

## Blue-Green Deployment Demo

Apply blue and green deployments:

```bash
kubectl apply -f k8s/blue-green/deployment-blue.yaml
kubectl apply -f k8s/blue-green/deployment-green.yaml
kubectl apply -f k8s/blue-green/service-active.yaml
```

To switch traffic to green, edit selector in `k8s/blue-green/service-active.yaml`:

```yaml
selector:
  app: disaster-response-api
  version: green
```

Then apply again:

```bash
kubectl apply -f k8s/blue-green/service-active.yaml
```

## Monitoring Setup (Prometheus + Grafana)

### Run Prometheus locally

```bash
docker run -d --name prometheus -p 9090:9090 \
  -v $(pwd)/monitoring/prometheus.yml:/etc/prometheus/prometheus.yml \
  prom/prometheus
```

Visit: http://localhost:9090

### Run Grafana locally

```bash
docker run -d --name grafana -p 3000:3000 grafana/grafana-oss
```

Visit: http://localhost:3000 (default login: admin/admin)

Import dashboard JSON from:
- `monitoring/grafana-dashboard.json`

## Terraform (IaC) Demo

This Terraform config simulates local infrastructure provisioning with `null_resource`.

```bash
cd terraform
terraform init
terraform apply -auto-approve
```

## CI/CD Pipeline Summary

The GitHub Actions workflow (`.github/workflows/ci-cd.yaml`) does the following on push to `main`:
1. Installs dependencies
2. Runs tests
3. Builds Docker image
4. Logs in to Docker Hub (using GitHub secrets)
5. Pushes image
6. Simulates Kubernetes deploy commands

## DevOps Architecture Explanation

1. **Application Layer**: FastAPI handles disaster simulation, shelter lookups, and SMS simulation in-memory.
2. **Container Layer**: Docker packages the app for consistent local/team environments.
3. **Orchestration Layer**: Kubernetes manifests deploy and scale app pods in Minikube.
4. **Delivery Layer**: GitHub Actions automates test-build-push-deploy pipeline.
5. **Observability Layer**: Prometheus scrapes `/metrics`; Grafana visualizes CPU/request trends.
6. **IaC Layer**: Terraform demonstrates declarative provisioning flow for infrastructure workflows.

## Team Collaboration Suggestion (3 Members)

- **Member 1 (Backend)**: API endpoints, logic, tests
- **Member 2 (DevOps/K8s)**: Docker + Kubernetes + autoscaling + blue-green
- **Member 3 (CI/CD + Monitoring + IaC)**: GitHub Actions, Prometheus/Grafana, Terraform, docs

---
This project is intentionally simple and modular for academic demos, viva, and local system presentations.
