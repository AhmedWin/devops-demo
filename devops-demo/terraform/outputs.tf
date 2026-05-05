output "instance_public_ip" {
  description = "Public IP of the EC2 instance"
  value       = aws_instance.app.public_ip
}

output "instance_id" {
  description = "EC2 Instance ID"
  value       = aws_instance.app.id
}

output "app_url" {
  description = "Application URL"
  value       = "http://${aws_instance.app.public_ip}:5000"
}

output "vpc_id" {
  description = "VPC ID"
  value       = aws_vpc.main.id
}
