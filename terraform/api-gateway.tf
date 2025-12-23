resource "aws_apigatewayv2_api" "http_api" {
  name          = "user-api"
  protocol_type = "HTTP"
  description   = "User Management HTTP API using Lambda and DynamoDB"

  cors_configuration {
    allow_origins = ["*"]
    allow_methods = ["GET", "POST", "DELETE", "OPTIONS"]
    allow_headers = ["content-type"]
  }

  tags = {
    Project = "User-Management-API"
    Env     = "dev"
  }
}
