provider "aws" {
  region = var.region
}

resource "aws_s3_bucket" "main" {
  bucket = "${var.project_name}-${random_id.bucket_id.hex}"

  tags = {
    Name = "${var.project_name}-bucket"
  }
}

resource "random_id" "bucket_id" {
  byte_length = 4
}