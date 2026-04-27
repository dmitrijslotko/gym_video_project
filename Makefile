.PHONY: help install test lint format check clean tf-init tf-validate tf-fmt tf-plan download upload web-dev web-build deploy-web deploy-lambda

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Install all dependencies
	pip install -r requirements.txt
	pip install -r requirements-dev.txt
	cd src/web && npm install

test: ## Run Python tests
	python -m pytest --tb=short -q

lint: ## Run linter
	ruff check src/downloader/ src/lambda/

format: ## Format code
	ruff format src/downloader/ src/lambda/

check: lint test ## Run lint + tests

clean: ## Remove build artifacts
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type d -name .pytest_cache -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf dist/ build/ *.egg-info/ coverage/
	rm -rf src/web/dist/

# --- Download & Upload ---

download: ## Download footage (START="2026-04-27 16:00:00" END="2026-04-27 22:00:00")
	python -m src.downloader.cli --start="$(START)" --end="$(END)"

# --- Web ---

web-build: ## Build React app for production
	cd src/web && npm run build

deploy-web: web-build ## Deploy React app to S3
	aws s3 sync src/web/dist/ s3://$$(terraform output -raw website_bucket_name) --delete

# --- Lambda ---

deploy-lambda: ## Package and deploy Lambda function
	cd src/lambda && zip -r ../../lambda.zip *.py
	aws lambda update-function-code --function-name $$(terraform output -raw lambda_function_name) --zip-file fileb://lambda.zip
	rm -f lambda.zip

# --- Terraform ---

tf-init: ## Initialize Terraform
	terraform init

tf-validate: ## Validate Terraform configuration
	terraform validate

tf-fmt: ## Format Terraform files
	terraform fmt -recursive

tf-plan: ## Run Terraform plan (requires TF_VAR_FILE)
	terraform plan -var-file="$(TF_VAR_FILE)"

tf-apply: ## Apply Terraform (requires TF_VAR_FILE)
	terraform apply -var-file="$(TF_VAR_FILE)"
