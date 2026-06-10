resource "aws_security_group" "ec2_web" {
  name        = "${local.name_prefix}-sg-ec2-web"
  description = "Stateful firewall for the EC2 Docker web application."
  vpc_id      = aws_vpc.main.id

  ingress {
    description = "HTTP access to the MVP portal"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  dynamic "ingress" {
    for_each = var.enable_ssh ? [1] : []

    content {
      description = "Optional SSH restricted to the administrative CIDR"
      from_port   = 22
      to_port     = 22
      protocol    = "tcp"
      cidr_blocks = [var.admin_ip_cidr]
    }
  }

  egress {
    description = "Outbound traffic for package installation, Docker bootstrap and AWS services"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = merge(local.common_tags, {
    Name = "${local.name_prefix}-sg-ec2-web"
  })
}

resource "aws_security_group" "rds" {
  name        = "${local.name_prefix}-sg-rds-mariadb"
  description = "Stateful firewall for private RDS MariaDB access from EC2 only."
  vpc_id      = aws_vpc.main.id

  ingress {
    description     = "MariaDB access only from the EC2 web security group"
    from_port       = 3306
    to_port         = 3306
    protocol        = "tcp"
    security_groups = [aws_security_group.ec2_web.id]
  }

  tags = merge(local.common_tags, {
    Name = "${local.name_prefix}-sg-rds-mariadb"
  })
}

