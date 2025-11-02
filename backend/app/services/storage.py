import boto3, os
from botocore.client import Config

def get_s3():
    endpoint = os.getenv("MINIO_ENDPOINT", "localhost:9000")
    access = os.getenv("MINIO_ACCESS_KEY", "minio")
    secret = os.getenv("MINIO_SECRET_KEY", "minio123")
    return boto3.client(
        "s3",
        endpoint_url=f"http://{endpoint}",
        aws_access_key_id=access,
        aws_secret_access_key=secret,
        config=Config(signature_version="s3v4")
    )

def ensure_bucket(bucket="media"):
    s3 = get_s3()
    try:
        s3.create_bucket(Bucket=bucket)
    except Exception:
        pass
