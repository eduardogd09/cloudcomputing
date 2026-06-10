output "ec2_public_ip" {
  description = "Public IP address of the EC2 Docker web instance."
  value       = aws_instance.web.public_ip
}

output "ec2_public_dns" {
  description = "Public DNS name of the EC2 Docker web instance."
  value       = aws_instance.web.public_dns
}

output "application_url" {
  description = "HTTP URL for the Mercantis MVP portal."
  value       = "http://${aws_instance.web.public_dns}"
}

output "rds_endpoint" {
  description = "Private RDS MariaDB endpoint. No credentials are exposed."
  value       = aws_db_instance.mariadb.endpoint
}

