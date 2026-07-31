output "cluster_endpoint" {
  description = "Endpoint for AWS EKS control plane"
  value       = module.eks.cluster_endpoint
}

output "cluster_security_group_id" {
  description = "Security group ID attached to the EKS cluster"
  value       = module.eks.cluster_security_group_id
}

output "region" {
  description = "AWS region"
  value       = var.aws_region
}

output "cluster_name" {
  description = "AWS EKS Cluster Name"
  value       = module.eks.cluster_name
}

output "vpc_id" {
  description = "AWS VPC ID"
  value       = module.vpc.vpc_id
}

output "alb_ingress_role_arn" {
  description = "IAM Role ARN for AWS Load Balancer Controller"
  value       = module.alb_ingress_irsa.iam_role_arn
}
