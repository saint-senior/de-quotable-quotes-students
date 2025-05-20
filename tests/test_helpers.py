import pytest
from unittest.mock import patch
from src.helpers_tasks import get_quote, get_parameter
from moto import mock_aws
import boto3
import os

@pytest.fixture(scope='class')
def ssm_client():
    with mock_aws():
        yield boto3.client('ssm')

@pytest.fixture(scope='class')
def aws_credentials():
    os.environ["AWS_ACCESS_KEY_ID"] = "test"
    os.environ[ "AWS_SECRET_ACCESS_KEY"] = "test"
    os.environ["AWS_SECURITY_TOKEN"] = "test"
    os.environ["AWS_SESSION_TOKEN"] = "test"
    os.environ[ "AWS_DEFAULT_REGION"] = "eu-west-2"

class TestGetQuote:
    """Tests the get_quote helper."""

    def test_get_quote_returns_status_and_formatted_dict(
        self, sample_quote_list, result_quote_1
    ):
        with patch("src.helpers_tasks.random.choice") as mock_choice:
            mock_choice.return_value = sample_quote_list[0]
            assert get_quote() == (200, result_quote_1)

    def test_get_quote_valid_url(self):
        status_code, _ = get_quote()
        assert status_code == 200

    def test_get_quote_error_response(self):
        with patch(
            "src.helpers_tasks.random.choice",
            side_effect=Exception("The requested resource could not be found"),
        ):
            status_code, response = get_quote()
            assert status_code == 500
            assert response == {
                "status_message": (
                    "Unexpected error: The requested resource could not be found"
                )
            }

class TestGetParameter:
        """Tests the get_parameter helper."""
        def test_get_parameter(self, ssm_client):
            ssm_client.put_parameter(
                Name="/foo/bar",
                Description="A test parameter",
                Value="this is it!",
                Type="SecureString",
                )
            result = get_parameter(ssm_client, '/foo/bar')
            assert result == "this is it!"

        def test_get_parameter_error_handling(self, ssm_client):
            response = get_parameter(ssm_client, '/different/parameter')
            assert response["status_message"] == "Failure"
