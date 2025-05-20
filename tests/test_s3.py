from src.s3_tasks import write_file_to_s3, read_file_from_s3
import pytest
from unittest.mock import patch
from src.helpers_tasks import get_quote, get_parameter
from moto import mock_aws
import boto3
import os

@pytest.fixture(scope='class')
def s3_client():
    with mock_aws():
        yield boto3.client('s3')

@pytest.fixture(scope='class')
def aws_credentials(s3_client):
    os.environ["AWS_ACCESS_KEY_ID"] = "test"
    os.environ[ "AWS_SECRET_ACCESS_KEY"] = "test"
    os.environ["AWS_SECURITY_TOKEN"] = "test"
    os.environ["AWS_SESSION_TOKEN"] = "test"
    os.environ[ "AWS_DEFAULT_REGION"] = "eu-west-2"


def test_write_file_to_s3(s3_client):
    test_bucket_name = "test_bucket"
    test_bucket_region = "eu-west-2"
    test_object_key = "test"
    s3_client.create_bucket(Bucket=test_bucket_name, CreateBucketConfiguration={"LocationConstraint": test_bucket_region})
    result = write_file_to_s3(s3_client, "tmp.txt", test_bucket_name,test_object_key)
    assert result == "success"

def test_write_file_to_s3_fail(s3_client):
    test_bucket_name = "test_bucket"
    test_bucket_region = "eu-west-2"
    test_object_key = "test"
    s3_client.create_bucket(Bucket=test_bucket_name, CreateBucketConfiguration={"LocationConstraint": test_bucket_region})
    result = write_file_to_s3(s3_client, "temp.txt", test_bucket_name,test_object_key)
    assert result == "failure"

def test_read_file_from_s3(s3_client):
    test_bucket_name = "test2_bucket"
    test_bucket_region = "eu-west-2"
    test_object_key = "test"
    s3_client.create_bucket(Bucket=test_bucket_name, CreateBucketConfiguration={"LocationConstraint": test_bucket_region})
    s3_client.upload_file("tmp.txt", test_bucket_name, test_object_key)
    result = read_file_from_s3(s3_client, test_bucket_name, test_object_key, "tmp.txt")
    assert result == "success"

def test_read_file_from_s3_fail(s3_client):
    test_bucket_name = "test2_bucket"
    test_bucket_region = "eu-west-2"
    test_object_key = "test"
    s3_client.create_bucket(Bucket=test_bucket_name, CreateBucketConfiguration={"LocationConstraint": test_bucket_region})
    result = read_file_from_s3(s3_client, test_bucket_name, test_object_key, "tmp.txt")
    assert result == "failure"