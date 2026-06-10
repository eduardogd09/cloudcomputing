locals {
  name_prefix = "${var.project_name}-${var.environment}"

  common_tags = {
    Project     = "Mercantis"
    Environment = "MVP"
    ManagedBy   = "Terraform"
    Owner       = "Eduardo"
    CostControl = "Academic-MVP"
  }
}

