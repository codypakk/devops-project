variable "region" {
  description = "aws region"
  type        = string
  default     = "ca-west-1"
}

variable "project_name" {
  description = "name of devops-project"
  type        = string
  default     = "devops-project"
}

variable "vpc_cidr" {
  type    = string
  default = "10.26.0.0/16"
}

variable "instance_type" {
  type    = string
  default = "t3.micro"
}

variable "my_ip_cidr" {
  type = string
}

variable "ssh_public_key_path" {
  type    = string
  default = "~/.ssh/devops-project.pub"
}