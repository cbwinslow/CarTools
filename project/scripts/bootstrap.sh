#!/usr/bin/env bash
set -euo pipefail
cp .env.example .env || true
echo "[+] Ensure 'awscli' supports custom endpoints; creating buckets..."
aws --endpoint-url http://localhost:9000 --region ${S3_REGION:-us-east-1} s3 mb s3://${S3_BUCKET_IMAGES:-autoinspect-images} || true
aws --endpoint-url http://localhost:9000 --region ${S3_REGION:-us-east-1} s3 mb s3://${S3_BUCKET_REPORTS:-autoinspect-reports} || true
echo "[+] Buckets ready."
