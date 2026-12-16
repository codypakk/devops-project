output "bucket_name" {
  description = "name of the devops-project bucket"
  value       = aws_s3_bucket.main.id
}