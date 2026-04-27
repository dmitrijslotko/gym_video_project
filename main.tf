data "aws_caller_identity" "current" {}
data "aws_region" "current" {}

terraform {
  required_version = ">= 1.0"
  # Using local backend for initial deployment.
  # Switch to S3 backend when CI/CD is configured:
  # backend "s3" { encrypt = "true" }
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    archive = {
      source  = "hashicorp/archive"
      version = "~> 2.0"
    }
  }
}

provider "aws" {
  region = "eu-north-1"
  default_tags {
    tags = local.global_tags
  }
}
