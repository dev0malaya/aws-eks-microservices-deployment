module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "20.14.0"

  cluster_name    = var.cluster_name
  cluster_version = "1.30"

  cluster_endpoint_public_access = true

  vpc_id     = module.vpc.vpc_id
  subnet_ids = module.vpc.private_subnets

  eks_managed_node_groups = {
    general = {
      name           = "eks-ecommerce-nodes"
      instance_types = var.node_instance_types

      min_size     = var.min_node_count
      max_size     = var.max_node_count
      desired_size = var.desired_node_count

      capacity_type = "ON_DEMAND"
      disk_size     = 50

      labels = {
        role = "general"
      }
    }
  }

  enable_cluster_creator_admin_permissions = true

  tags = {
    Environment = var.environment
    Terraform   = "true"
  }
}
