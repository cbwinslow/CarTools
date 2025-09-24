from typing import Literal
import boto3, os

S3_ENDPOINT = os.getenv("S3_ENDPOINT", "http://minio:9000")
S3_REGION = os.getenv("S3_REGION", "us-east-1")
S3_ACCESS_KEY = os.getenv("S3_ACCESS_KEY", "minio")
S3_SECRET_KEY = os.getenv("S3_SECRET_KEY", "minio12345")
S3_BUCKET_IMAGES = os.getenv("S3_BUCKET_IMAGES", "autoinspect-images")
S3_BUCKET_REPORTS = os.getenv("S3_BUCKET_REPORTS", "autoinspect-reports")

_session = boto3.session.Session()
s3 = _session.client("s3", endpoint_url=S3_ENDPOINT, region_name=S3_REGION,
    aws_access_key_id=S3_ACCESS_KEY, aws_secret_access_key=S3_SECRET_KEY)

def ensure_bucket(name: str)->None:
    try:
        s3.head_bucket(Bucket=name)
    except Exception:
        s3.create_bucket(Bucket=name)

def presign_put(key: str, bucket: Literal["images","reports"]="images", minutes:int=10):
    ensure_bucket(S3_BUCKET_IMAGES if bucket=="images" else S3_BUCKET_REPORTS)
    b = S3_BUCKET_IMAGES if bucket=="images" else S3_BUCKET_REPORTS
    return s3.generate_presigned_url("put_object",
        Params={"Bucket": b, "Key": key}, ExpiresIn=minutes*60)

def presign_get(key: str, bucket: Literal["images","reports"]="images", minutes:int=10):
    b = S3_BUCKET_IMAGES if bucket=="images" else S3_BUCKET_REPORTS
    return s3.generate_presigned_url("get_object",
        Params={"Bucket": b, "Key": key}, ExpiresIn=minutes*60)
