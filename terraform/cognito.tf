resource "aws_cognito_user_pool" "user_pool" {
  name = "users-auth-pool"
}

resource "aws_cognito_user_pool_client" "user_pool_client" {
  name         = "users-client"
  user_pool_id = aws_cognito_user_pool.user_pool.id

  generate_secret = false
  explicit_auth_flows = [
    "ALLOW_USER_PASSWORD_AUTH",
    "ALLOW_REFRESH_TOKEN_AUTH"
  ]
}
