variable "aws_region" {
  description = "AWS region for EKS deployment"
  type        = string
  default     = "us-east-1"
}

variable "cluster_name" {
  description = "AWS EKS Cluster Name"
  type        = string
  default     = "eks-ecommerce-cluster"
}

variable "environment" {
  description = "Deployment Environment"
  type        = string
  default     = "production"
}

variable "vpc_cidr" {
  description = "VPC CIDR Block"
  type        = string
  default     = "10.0.0.0/16"
}

variable "node_instance_types" {
  description = "EC2 Instance types for EKS managed node group"
  type        = list(string)
  default     = ["t3.medium", "m5.large"]
}

variable "min_node_count" {
  description = "Minimum nodes in EKS managed node group"
  type        = number
  default     = 2
}

variable "max_node_count" {
  description = "Maximum nodes in EKS managed node group"
  type        = number
  default     = 10
}

variable "desired_node_count" {
  description = "Desired nodes in EKS managed node group"
  type        = number
  default     = 3
}
