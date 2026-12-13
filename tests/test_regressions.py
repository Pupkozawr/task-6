from unittest.mock import patch, Mock

import pytest
import requests

from ru.hse.OperationResponse import OperationResponse as R
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.AccountManager import AccountManager


@pytest.mark.parametrize("body", [None, "text|with|pipes", 42, 0.5, {"a": 1}])
def test_response_roundtrip(body):
    result = R.from_string(R(R.SUCCEED, body).to_result_string())
    assert result.code == R.SUCCEED
    assert result.body == body


def test_nested_response_and_string():
    result = R.from_string(
        R(R.INCORRECT_RESPONSE, R(R.NO_MONEY, 1.0)).to_result_string()
    )
    assert result.body.code == R.NO_MONEY
    assert result.body.body == 1.0
    assert "1.0" in str(result)


def test_withdraw_transport():
    with patch("requests.post", return_value=Mock(text="0")) as post:
        assert (
            ApiClient("https://example.test").withdraw("user", 0, 1.0).code == R.SUCCEED
        )
    assert post.call_args.kwargs["timeout"] == 10
    assert post.call_args.kwargs.get("verify", True)


def test_transport_timeout():
    with patch("requests.post", side_effect=requests.Timeout):
        assert (
            ApiClient("https://example.test").get_balance("user", 0).code
            == R.UNDEFINED_ERROR
        )


def test_zero_session():
    auth, data = Mock(), Mock()
    auth.register.return_value = R(R.SUCCEED, 0)
    auth.logout.return_value = R(R.SUCCEED)
    manager = AccountManager(auth, data)
    account = manager.register("user", "secret")
    assert account.active_session == 0
    assert manager.logout(account)
