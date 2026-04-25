#!/bin/bash
set -e

# Use absolute path for project root
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PROJECT_ROOT"

REGION="us-east-1"
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
ECR_REPO_NAME="prime-microservice-repo"
ECR_URL="$ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/$ECR_REPO_NAME"

echo "🚀 Step 1: Provisioning ECR repository..."
cd "$PROJECT_ROOT/terraform"
terraform init
terraform apply -target=aws_ecr_repository.lambda_repo -auto-approve -lock=false

echo "🐳 Step 2: Building and Pushing Docker image..."
cd "$PROJECT_ROOT"

# Build from root using the Dockerfile in docker/
docker build -t $ECR_REPO_NAME -f docker/Dockerfile .

echo "🔐 Logging into ECR..."
aws ecr get-login-password --region $REGION | docker login --username AWS --password-stdin $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com

echo "🏷️ Tagging and Pushing..."
docker tag $ECR_REPO_NAME:latest $ECR_URL:latest
docker push $ECR_URL:latest

echo "🚀 Step 3: Deploying full infrastructure..."
cd "$PROJECT_ROOT/terraform"
terraform apply -auto-approve -lock=false

API_URL=$(terraform output -raw api_url)
echo "✅ Deployment complete!"
echo "🔗 API URL: $API_URL"
echo "🔢 Test: curl -X GET \"$API_URL/primes?start=1&end=10\""
