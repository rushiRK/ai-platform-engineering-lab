import os

import boto3
from botocore.config import Config

from app import create_app
from bedrock_provider import BedrockProvider


def build_app():
    client = boto3.client(
        "bedrock-runtime",
        region_name=os.getenv("AWS_REGION", "us-east-1"),
        config=Config(
            connect_timeout=5,
            read_timeout=60,
            retries={"mode": "standard", "total_max_attempts": 1},
        ),
    )
    provider = BedrockProvider(
        client=client,
        model_id=os.getenv("BEDROCK_MODEL_ID", "amazon.nova-micro-v1:0"),
    )
    return create_app(provider.generate)