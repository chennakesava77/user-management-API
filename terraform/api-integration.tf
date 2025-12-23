resource "aws_apigatewayv2_integration" "lambda_integration" {
  api_id = aws_apigatewayv2_api.http_api.id

  integration_type   = "AWS_PROXY"
  integration_uri    = aws_lambda_function.user_lambda.invoke_arn
  integration_method = "POST"

  payload_format_version = "2.0"

  timeout_milliseconds = 30000
}
