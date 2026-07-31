# AWS EKS Microservices E-Commerce Application Deployment Repository

[![AWS EKS](https://img.shields.io/badge/AWS-EKS%20v1.30-orange.svg)](https://aws.amazon.com/eks/)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-v1.30-blue.svg)](https://kubernetes.io/)
[![Helm](https://img.shields.io/badge/Helm-v3-navy.svg)](https://helm.sh/)
[![Terraform](https://img.shields.io/badge/Terraform-v1.5+-purple.svg)](https://www.terraform.io/)
[![Prometheus & Grafana](https://img.shields.io/badge/Monitoring-Prometheus%20%26%20Grafana-red.svg)](https://prometheus.io/)

Production-grade deployment repository for a high-availability, auto-scaling microservices e-commerce application on **AWS Elastic Kubernetes Service (EKS)**. Includes microservices source code, modular Kubernetes manifests, Helm v3 multi-environment charts, Prometheus & Grafana monitoring stack, and Terraform infrastructure-as-code.

---

## 🏗️ Architecture Overview

```mermaid
flowchart TD
    subgraph Internet ["Public Internet & DNS"]
        Client["🌐 Web Browser / Client"]
        Route53["DNS: Route 53 (ecommerce.dev0malaya.com)"]
    end

    subgraph AWS_EKS ["AWS Elastic Kubernetes Service (EKS Cluster)"]
        subgraph IngressLayer ["Ingress & Traffic Routing"]
            Ingress["NGINX Ingress Controller / ALB"]
        end

        subgraph K8sNamespace ["Namespace: ecommerce-app"]
            Frontend["frontend-service (React/Node) - Port 3000"]
            Auth["auth-service (Python/Flask) - Port 5001"]
            Product["product-service (Python/FastAPI) - Port 5002"]
            Order["order-service (Python/Flask) - Port 5003"]
            Payment["payment-service (Python/Flask) - Port 5004"]
            Notification["notification-service (Python/Celery) - Port 5005"]
            
            HPA["HorizontalPodAutoscaler (CPU Target: 70%)"]
            Config["ConfigMaps & Secrets"]
        end

        subgraph MonitoringNamespace ["Namespace: monitoring"]
            Prometheus["Prometheus Server"]
            Grafana["Grafana Dashboard (Port 3000)"]
            NodeExporter["Node Exporter & kube-state-metrics"]
        end
    end

    Client --> Route53
    Route53 --> Ingress
    Ingress --> Frontend
    Ingress --> Auth
    Ingress --> Product
    Ingress --> Order
    Ingress --> Payment
    Ingress --> Notification

    HPA -. Monitor CPU % .-> Frontend & Auth & Product & Order & Payment & Notification
    Prometheus -. Scrape Metrics .-> K8sNamespace
    Grafana --> Prometheus
```

---

## 📁 Repository Directory Structure

```
aws-eks-microservices-deployment/
├── .gitignore                      # Git ignore rules for Terraform, Python, Node & OS
├── README.md                       # Complete documentation & deployment guide
├── src/                            # Microservices source code & Dockerfiles
│   ├── frontend/                   # React/Node.js web UI server
│   ├── auth-service/               # Python/Flask Authentication microservice
│   ├── product-service/            # Python/FastAPI Product Catalog microservice
│   ├── order-service/              # Python/Flask Order Processing microservice
│   ├── payment-service/            # Python/Flask Payment Gateway microservice
│   └── notification-service/       # Python/Flask & Celery Notification microservice
├── k8s/                            # Modular Kubernetes manifests
│   ├── namespaces.yaml             # Namespace definition
│   ├── configmap.yaml              # ConfigMap configuration
│   ├── secret.yaml                 # Base64 secret storage
│   ├── ingress.yaml                # NGINX Ingress controller resource
│   ├── frontend/                   # Frontend Deployment, Service, HPA
│   ├── auth-service/               # Auth Deployment, Service, HPA
│   ├── product-service/            # Product Deployment, Service, HPA
│   ├── order-service/              # Order Deployment, Service, HPA
│   ├── payment-service/            # Payment Deployment, Service, HPA
│   └── notification-service/       # Notification Deployment, Service, HPA
├── helm/                           # Helm v3 Chart templates
│   └── ecommerce-app/
│       ├── Chart.yaml              # Helm chart metadata
│       ├── values.yaml             # Default configuration values
│       ├── values-dev.yaml         # Development environment overrides
│       ├── values-staging.yaml     # Staging environment overrides
│       ├── values-prod.yaml        # Production environment overrides
│       └── templates/              # Kubernetes template generators
│           ├── _helpers.tpl
│           ├── configmap.yaml
│           ├── secret.yaml
│           ├── deployment.yaml
│           ├── service.yaml
│           ├── hpa.yaml
│           └── ingress.yaml
├── monitoring/                     # Monitoring stack configuration
│   ├── kube-prometheus-stack-values.yaml
│   ├── grafana-dashboard.json      # Custom Grafana performance dashboard
│   ├── setup-monitoring.sh         # Linux/macOS setup script
│   └── setup-monitoring.ps1        # Windows PowerShell setup script
└── terraform/                      # Infrastructure as Code (IaC)
    ├── main.tf                     # Provider & backend setup
    ├── variables.tf                # Input variables
    ├── outputs.tf                  # Cluster output attributes
    ├── vpc.tf                      # AWS VPC module setup
    ├── eks.tf                      # AWS EKS module setup
    └── iam.tf                      # IAM Roles for Service Accounts (IRSA)
```

---

## 🚀 Step-by-Step Deployment Guide

### Prerequisites
- [AWS CLI v2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) configured with administrative credentials (`aws configure`).
- [Terraform v1.5+](https://developer.hashicorp.com/terraform/downloads) installed.
- [kubectl](https://kubernetes.io/docs/tasks/tools/) installed.
- [Helm v3](https://helm.sh/docs/intro/install/) installed.
- [Docker Engine](https://docs.docker.com/get-docker/) installed.

---

### Step 1: Provision AWS EKS Infrastructure with Terraform

```bash
cd terraform/

# 1. Initialize Terraform plugins
terraform init

# 2. Plan infrastructure changes
terraform plan -out=tfplan

# 3. Apply Terraform configuration to build VPC and EKS cluster
terraform apply tfplan
```

Configure your local `kubectl` context to connect to the newly created EKS cluster:
```bash
aws eks update-kubeconfig --region us-east-1 --name eks-ecommerce-cluster
kubectl get nodes
```

---

### Step 2: Build & Push Docker Container Images

```bash
# Set environment variables
export REGISTRY="ghcr.io/dev0malaya"

# Build and push all 6 microservice images
for service in frontend auth-service product-service order-service payment-service notification-service; do
  docker build -t ${REGISTRY}/${service}:v1.0.0 ./src/${service}
  docker push ${REGISTRY}/${service}:v1.0.0
done
```

---

### Step 3: Deploy Microservices via Helm Chart

Deploy to **Development**, **Staging**, or **Production**:

#### Deploy to Production:
```bash
# Create namespace
kubectl create namespace ecommerce-app

# Deploy using Helm with production values
helm upgrade --install ecommerce-app ./helm/ecommerce-app \
  --namespace ecommerce-app \
  -f ./helm/ecommerce-app/values-prod.yaml
```

#### Verify Deployment:
```bash
kubectl get all -n ecommerce-app
kubectl get hpa -n ecommerce-app
kubectl get ingress -n ecommerce-app
```

---

### Step 4: Setup Prometheus & Grafana Monitoring Stack

Run the setup script for your platform:

**Linux / macOS:**
```bash
chmod +x ./monitoring/setup-monitoring.sh
./monitoring/setup-monitoring.sh
```

**Windows PowerShell:**
```powershell
.\monitoring\setup-monitoring.ps1
```

#### Access Grafana Dashboard:
1. Port-forward the Grafana service:
   ```bash
   kubectl port-forward svc/prometheus-stack-grafana 3000:80 -n monitoring
   ```
2. Open `http://localhost:3000` in your browser.
3. Login with credentials:
   - **Username**: `admin`
   - **Password**: `AdminEKSMonitoringPassword123!`
4. Import `monitoring/grafana-dashboard.json` to view real-time pod CPU/Memory metrics and HPA scaling events.

---

## ⚡ HPA Auto-Scaling Load Test

To simulate heavy traffic and verify that the Horizontal Pod Autoscaler (HPA) scales pods from **2 up to 10 replicas** when CPU exceeds **70%**:

### 1. Monitor HPA in real time (in Terminal 1):
```bash
kubectl get hpa -n ecommerce-app -w
```

### 2. Launch Load Generator (in Terminal 2):
```bash
kubectl run load-generator -n ecommerce-app --rm -i --tty --image=busybox:1.36 -- /bin/sh -c "while true; do wget -q -O- http://frontend:3000/health; done"
```

### Expected Behavior:
- CPU utilization will spike above 70%.
- HPA triggers pod autoscaling automatically:
  ```
  NAME                 REFERENCE                  TARGETS    MINPODS   MAXPODS   REPLICAS   AGE
  frontend-hpa         Deployment/frontend        145%/70%   2         10        5          3m
  ```

---

## 🔒 Security Best Practices

- **Non-Root Execution**: Microservices containers run under unprivileged user contexts (`appuser`, UID `1000`).
- **IRSA (IAM Roles for Service Accounts)**: Fine-grained AWS IAM permissions for AWS Load Balancer Controller and External DNS via OIDC.
- **Resource Constraints**: Explicit CPU and Memory `requests` and `limits` on every container preventing noisy-neighbor resource exhaustion.
- **TLS/SSL Encryption**: Ingress configured for automatic SSL certificate issuance via cert-manager and Route 53.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for details.

Developed with ❤️ by **dev0malaya** for AWS EKS Production Architectures.
