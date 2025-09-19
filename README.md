# Wisecow DevOps Assignment

This repository contains:

- Containerized **Wisecow app** (`app.py` + Dockerfile)
- Kubernetes manifests (`k8s/`)
- GitHub Actions workflow for CI/CD (`.github/workflows/ci-cd.yaml`)
- Two scripts for Problem Statement 2 (`scripts/`)
- Optional KubeArmor zero-trust policy (`security/`)

## 🚀 Quick Start

### Run locally with Docker
```bash
docker build -t wisecow-app .
docker run -p 8080:8080 wisecow-app
# open http://localhost:8080
```

### Deploy on Minikube
```bash
minikube start
kubectl apply -f k8s/
minikube service wisecow-service --url
```

### TLS Setup
Generate a self-signed cert and apply ingress:
```bash
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout tls.key -out tls.crt -subj "/CN=wisecow.local/O=wisecow"

kubectl create secret tls wisecow-tls --key tls.key --cert tls.crt
kubectl apply -f k8s/ingress.yaml
```

### Scripts
```bash
python3 scripts/health_monitor.py
python3 scripts/app_health_check.py
```

---
Happy Hacking 🚀
