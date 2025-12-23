# User Management API 🚀

A production-ready **Serverless User Management REST API** built using **AWS Lambda, API Gateway (HTTP API), DynamoDB**, and **Terraform**.

---

## 📌 Features
- Create, Read, Update, Delete users (CRUD)
- Serverless architecture
- Infrastructure as Code (Terraform)
- CloudWatch logging
- Secure IAM roles
- HTTP API (low latency & cost)

---

## 🧱 Architecture

Client → API Gateway → Lambda → DynamoDB

---

## 🛠️ Tech Stack
- AWS Lambda (Python 3.9)
- API Gateway (HTTP API)
- DynamoDB
- Terraform
- AWS IAM
- CloudWatch Logs

---

## 📂 Project Structure
User Management API/
├── lambda/
│ ├── handler.py
│ └── function.zip
├── terraform/
│ ├── main.tf
│ ├── lambda.tf
│ ├── api-gateway.tf
│ ├── dynamodb.tf
│ ├── outputs.tf
│ └── variables.tf
└── README.md


---

## 🚀 API Endpoints

### Create User
```bash
POST /users

## get user
GET /users?UserId=1

##Update user
PUT /users

##Delete user
DELETE /users?UserId=1


## Test Commands
curl -X POST "$API_URL/users" \
-H "Content-Type: application/json" \
-d '{"UserId":"1","name":"Kesava","email":"kesava@gmail.com"}'
