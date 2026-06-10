variable "aws_region" {
  description = "AWS region for the MVP."
  type        = string
  default     = "sa-east-1"
}

variable "project_name" {
  description = "Project name used in resource names."
  type        = string
  default     = "mercantis"
}

variable "environment" {
  description = "Environment name used in resource names."
  type        = string
  default     = "mvp"
}

variable "vpc_cidr" {
  description = "CIDR block for the VPC."
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidr" {
  description = "CIDR block for the public EC2 subnet."
  type        = string
  default     = "10.0.1.0/24"
}

variable "private_db_subnet_a_cidr" {
  description = "CIDR block for the first private DB subnet."
  type        = string
  default     = "10.0.21.0/24"
}

variable "private_db_subnet_b_cidr" {
  description = "CIDR block for the second private DB subnet."
  type        = string
  default     = "10.0.22.0/24"
}

variable "admin_ip_cidr" {
  description = "Administrative CIDR allowed to access SSH when enable_ssh is true."
  type        = string
  default     = "127.0.0.1/32"

  validation {
    condition     = var.admin_ip_cidr != "0.0.0.0/0"
    error_message = "admin_ip_cidr must never be 0.0.0.0/0."
  }
}

variable "enable_ssh" {
  description = "Whether to allow SSH from admin_ip_cidr. Prefer SSM Session Manager."
  type        = bool
  default     = false
}

variable "instance_type" {
  description = "EC2 instance type. Prefer AWS Free Tier eligible classes."
  type        = string
  default     = "t3.micro"
}

variable "db_instance_class" {
  description = "RDS instance class. Prefer AWS Free Tier eligible classes."
  type        = string
  default     = "db.t3.micro"
}

variable "db_name" {
  description = "Initial MariaDB database name."
  type        = string
  default     = "mercantisdb"
}

variable "db_username" {
  description = "MariaDB administrator username."
  type        = string
  default     = "mercantisadmin"

  validation {
    condition     = can(regex("^[A-Za-z][A-Za-z0-9]{0,15}$", var.db_username))
    error_message = "db_username must start with a letter and contain only up to 16 alphanumeric characters."
  }
}

variable "db_password" {
  description = "MariaDB administrator password. Provide via TF_VAR_db_password or local terraform.tfvars."
  type        = string
  sensitive   = true
}
