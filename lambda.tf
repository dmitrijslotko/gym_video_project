data "archive_file" "lambda_zip" {
  type        = "zip"
  source_file = "${path.module}/src/lambda/list_footage.py"
  output_path = "${path.module}/lambda.zip"
}

resource "aws_lambda_function" "list_footage" {
  function_name    = "${local.general.project}-list-footage-${local.general.environment}"
  role             = aws_iam_role.lambda_exec.arn
  handler          = "list_footage.handler"
  runtime          = "python3.12"
  filename         = data.archive_file.lambda_zip.output_path
  source_code_hash = data.archive_file.lambda_zip.output_base64sha256
  timeout          = 30

  environment {
    variables = {
      FOOTAGE_S3_BUCKET      = aws_s3_bucket.footage.id
      PRESIGN_EXPIRY_SECONDS = "3600"
    }
  }
}

# --- API Gateway HTTP API ---

resource "aws_apigatewayv2_api" "footage" {
  name          = "${local.general.project}-api-${local.general.environment}"
  protocol_type = "HTTP"

  cors_configuration {
    allow_origins = ["*"]
    allow_methods = ["GET", "OPTIONS"]
    allow_headers = ["*"]
    max_age       = 3600
  }
}

resource "aws_apigatewayv2_stage" "default" {
  api_id      = aws_apigatewayv2_api.footage.id
  name        = "$default"
  auto_deploy = true
}

resource "aws_apigatewayv2_integration" "lambda" {
  api_id                 = aws_apigatewayv2_api.footage.id
  integration_type       = "AWS_PROXY"
  integration_uri        = aws_lambda_function.list_footage.invoke_arn
  payload_format_version = "2.0"
}

resource "aws_apigatewayv2_route" "cameras" {
  api_id    = aws_apigatewayv2_api.footage.id
  route_key = "GET /api/cameras"
  target    = "integrations/${aws_apigatewayv2_integration.lambda.id}"
}

resource "aws_apigatewayv2_route" "footage" {
  api_id    = aws_apigatewayv2_api.footage.id
  route_key = "GET /api/footage"
  target    = "integrations/${aws_apigatewayv2_integration.lambda.id}"
}

resource "aws_apigatewayv2_route" "dates" {
  api_id    = aws_apigatewayv2_api.footage.id
  route_key = "GET /api/dates"
  target    = "integrations/${aws_apigatewayv2_integration.lambda.id}"
}

resource "aws_lambda_permission" "apigw" {
  statement_id  = "AllowAPIGatewayInvoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.list_footage.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_apigatewayv2_api.footage.execution_arn}/*/*"
}
