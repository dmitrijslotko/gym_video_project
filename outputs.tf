output "website_bucket_name" {
  value       = aws_s3_bucket.website.id
  description = "S3 bucket name for the React SPA"
}

output "footage_bucket_name" {
  value       = aws_s3_bucket.footage.id
  description = "S3 bucket name for video footage"
}

output "cloudfront_domain" {
  value       = aws_cloudfront_distribution.main.domain_name
  description = "CloudFront distribution domain for the web portal"
}

output "lambda_function_name" {
  value       = aws_lambda_function.list_footage.function_name
  description = "Lambda function name for deployment"
}

output "api_url" {
  value       = aws_apigatewayv2_stage.default.invoke_url
  description = "API Gateway URL for the footage API"
}
