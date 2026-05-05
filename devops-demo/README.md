# 🚀 DevOps Demo — AhmedWin

A full-stack DevOps demo project featuring a Python Flask app with Docker, Kubernetes, Terraform (AWS), and GitHub Actions CI/CD.

---

## 📁 Project Structure

```
devops-demo/
├── app/
│   ├── app.py              # Flask application
│   ├── requirements.txt    # Python dependencies
│   └── test_app.py         # Unit tests
├── k8s/
│   ├── deployment.yaml     # Kubernetes Deployment
│   ├── service.yaml        # Kubernetes Service (LoadBalancer)
│   └── configmap.yaml      # App configuration
├── terraform/
│   ├── main.tf             # AWS infrastructure (VPC, EC2, SG)
│   ├── variables.tf        # Input variables
│   └── outputs.tf          # Output values
├── .github/
│   └── workflows/
│       └── ci-cd.yml       # GitHub Actions pipeline
├── Dockerfile              # Multi-stage Docker build
├── docker-compose.yml      # Local development setup
└── README.md
```

---

## 🐍 Flask App

Three endpoints:

| Route     | Description                        |
|-----------|------------------------------------|
| `/`       | Welcome message + host info        |
| `/health` | Health check (returns 200 OK)      |
| `/info`   | App metadata (author, environment) |

---

## 🐳 Docker

**Build & run locally:**

```bash
docker build -t devops-demo .
docker run -p 5000:5000 devops-demo
```

**Or with Docker Compose:**

```bash
docker-compose up --build
```

Visit: http://localhost:5000

---

## ☸️ Kubernetes

```bash
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

# Check status
kubectl get pods -l app=devops-demo
kubectl get svc devops-demo-service
```

---

## 🌍 Terraform (AWS)

Provisions: VPC, Subnet, Internet Gateway, Security Group, EC2 instance.

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

**Required secrets/env vars:**
- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`

---

## ⚙️ GitHub Actions CI/CD

The pipeline runs automatically on push to `main`:

| Job              | Trigger       | What it does                          |
|------------------|---------------|---------------------------------------|
| `test`           | Every push    | Runs pytest unit tests                |
| `build`          | main branch   | Builds & pushes Docker image to GHCR  |
| `terraform-plan` | main branch   | Validates & plans infrastructure      |
| `deploy-k8s`     | main branch   | Deploys to Kubernetes cluster         |

**Required GitHub Secrets:**

| Secret                  | Description                    |
|-------------------------|--------------------------------|
| `AWS_ACCESS_KEY_ID`     | AWS credentials                |
| `AWS_SECRET_ACCESS_KEY` | AWS credentials                |
| `KUBECONFIG`            | Base64-encoded kubeconfig file |

---

## 🧪 Running Tests Locally

```bash
cd app
pip install -r requirements.txt
pytest test_app.py -v
```

---

## 👤 Author

**AhmedWin** — [github.com/AhmedWin](https://github.com/AhmedWin)
