########################################
# API Gateway
########################################
output "api_gateway_id" {
  description = "API Gateway HTTP API ID"
  value       = aws_apigatewayv2_api.http_api.id
}

output "api_gateway_url" {
  description = "Base URL of the User Management HTTP API"
  value       = aws_apigatewayv2_api.http_api.api_endpoint
}

########################################
# Lambda
########################################
output "lambda_function_name" {
  description = "Lambda function handling user operations"
  value       = aws_lambda_function.user_lambda.function_name
}

########################################
# DynamoDB
########################################
output "dynamodb_table_name" {
  description = "DynamoDB table storing user data"
  value       = aws_dynamodb_table.users.name
}

########################################
# Cognito (JWT)
########################################
output "cognito_user_pool_id" {
  description = "Cognito User Pool ID"
  value       = aws_cognito_user_pool.user_pool.id
}

output "cognito_user_pool_client_id" {
  description = "Cognito User Pool App Client ID"
  value       = aws_cognito_user_pool_client.user_pool_client.id
}

output "cognito_issuer_url" {
  description = "JWT Issuer URL"
  value       = "https://cognito-idp.ap-south-1.amazonaws.com/${aws_cognito_user_pool.user_pool.id}"
}

output "api_gateway_authorizer_id" {
  description = "JWT Authorizer ID"
  value       = aws_apigatewayv2_authorizer.cognito_jwt.id
}
