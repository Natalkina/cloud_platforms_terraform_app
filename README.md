# Sunshine App — GCP Cloud Run + Terraform

Simple Flask app displaying a sunshine page, deployed to GCP Cloud Run via Terraform.

## Architecture

- **GCP Artifact Registry** — Docker image storage
- **GCP Cloud Run** — serverless container hosting

## Prerequisites

- [Google Cloud SDK](https://cloud.google.com/sdk/docs/install)
- [Terraform](https://developer.hashicorp.com/terraform/install)
- [Docker](https://docs.docker.com/get-docker/)
- GCP project with billing enabled

## Deploy

### 1. Authenticate

```bash
gcloud auth login
gcloud auth application-default login
gcloud config set project YOUR_GCP_PROJECT_ID
```

### 2. Set your project ID

Edit `terraform/terraform.tfvars`:
```
project_id = "YOUR_GCP_PROJECT_ID"
```

### 3. Create infrastructure

```bash
cd terraform
terraform init
terraform apply
```

### 4. Build & push Docker image

```bash
cd ..
gcloud auth configure-docker europe-west1-docker.pkg.dev

docker build -t europe-west1-docker.pkg.dev/YOUR_GCP_PROJECT_ID/sunshine-app/sunshine-app:latest .
docker push europe-west1-docker.pkg.dev/YOUR_GCP_PROJECT_ID/sunshine-app/sunshine-app:latest
```

### 5. Redeploy Cloud Run (to pick up the image)

```bash
cd terraform
terraform apply
```

The app URL will be shown in the output.

## Cleanup

```bash
cd terraform
terraform destroy
```
