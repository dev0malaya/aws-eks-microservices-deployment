Write-Host "=== Deploying Prometheus & Grafana Stack on AWS EKS ===" -ForegroundColor Green

# 1. Add Helm Repo
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

# 2. Create Monitoring Namespace
kubectl create namespace monitoring --dry-run=client -o yaml | kubectl apply -f -

# 3. Install Prometheus Stack
helm upgrade --install prometheus-stack prometheus-community/kube-prometheus-stack `
  --namespace monitoring `
  -f monitoring/kube-prometheus-stack-values.yaml

# 4. ConfigMap for Custom Dashboard
kubectl create configmap grafana-custom-dashboard `
  --from-file=eks-ecommerce-dash.json=monitoring/grafana-dashboard.json `
  -n monitoring --dry-run=client -o yaml | kubectl apply -f -

Write-Host "=== Monitoring Stack Setup Complete ===" -ForegroundColor Green
Write-Host "Port forward Grafana: kubectl port-forward svc/prometheus-stack-grafana 3000:80 -n monitoring" -ForegroundColor Yellow
