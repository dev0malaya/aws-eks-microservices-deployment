#!/usr/bin/env bash
set -e

echo "=== Deploying Prometheus & Grafana Stack on AWS EKS ==="

# 1. Add Prometheus Helm Repository
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

# 2. Create Monitoring Namespace
kubectl create namespace monitoring --dry-run=client -o yaml | kubectl apply -f -

# 3. Install/Upgrade kube-prometheus-stack
helm upgrade --install prometheus-stack prometheus-community/kube-prometheus-stack \
  --namespace monitoring \
  -f monitoring/kube-prometheus-stack-values.yaml

# 4. Create ConfigMap for Custom Grafana Dashboard
kubectl create configmap grafana-custom-dashboard \
  --from-file=eks-ecommerce-dash.json=monitoring/grafana-dashboard.json \
  -n monitoring --dry-run=client -o yaml | kubectl apply -f -

echo "=== Monitoring Stack Setup Complete ==="
echo "Access Grafana via service URL or port-forwarding:"
echo "kubectl port-forward svc/prometheus-stack-grafana 3000:80 -n monitoring"
