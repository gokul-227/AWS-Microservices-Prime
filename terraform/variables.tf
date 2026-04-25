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
  default = "postgresql://mypostgresdb:B2NQlRUI8LkMUwbIS6qRtJZffqLxUwcY@dpg-d7mc3kt7vvec738huo1g-a.virginia-postgres.render.com/mypostgresdb_smak"
}
