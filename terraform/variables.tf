variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "project_name" {
  type    = string
  default = "prime-microservice"
}

variable "database_url" {
  type    = string
  default = "postgresql://mypostgresdb:REDACTED_PASSWORD@db.example.invalid/mypostgresdb_smak"
}
