from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    api_host: str = Field(default="0.0.0.0")
    api_port: int = Field(default=8000)
    postgres_user: str = Field(default="autoinspect")
    postgres_password: str = Field(default="autoinspect")
    postgres_db: str = Field(default="autoinspect")
    postgres_host: str = Field(default="postgres")
    postgres_port: int = Field(default=5432)
    redis_url: str = Field(default="redis://redis:6379/0")
    s3_endpoint: str = Field(default="http://minio:9000")
    s3_region: str = Field(default="us-east-1")
    s3_access_key: str = Field(default="minio")
    s3_secret_key: str = Field(default="minio12345")
    s3_bucket_images: str = Field(default="autoinspect-images")
    s3_bucket_reports: str = Field(default="autoinspect-reports")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
