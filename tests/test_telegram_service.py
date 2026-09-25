from unittest.mock import MagicMock, patch
import requests
from services.telegram_service import send_message


def test_send_message_success():
    session = MagicMock(spec=requests.Session)
    mock_response = MagicMock()
    mock_response.status_code = 200
    session.post.return_value = mock_response

    result = send_message(session, "@testchannel", "Hello World")
    assert result is True
    assert session.post.call_count == 1


@patch("time.sleep", return_value=None)
def test_send_message_retry_and_succeed(mock_sleep):
    session = MagicMock(spec=requests.Session)
    fail_response = MagicMock()
    fail_response.status_code = 500
    fail_response.text = "Internal Server Error"

    success_response = MagicMock()
    success_response.status_code = 200

    session.post.side_effect = [fail_response, success_response]

    result = send_message(session, "@testchannel", "Hello World")
    assert result is True
    assert session.post.call_count == 2


@patch("time.sleep", return_value=None)
def test_send_message_failure_after_retries(mock_sleep):
    session = MagicMock(spec=requests.Session)
    fail_response = MagicMock()
    fail_response.status_code = 400
    fail_response.text = "Bad Request: can't parse entities"

    session.post.return_value = fail_response

    result = send_message(session, "@testchannel", "Hello World")
    assert result is False
    assert session.post.call_count == 3


@patch("time.sleep", return_value=None)
def test_send_message_connection_exception(mock_sleep):
    session = MagicMock(spec=requests.Session)
    session.post.side_effect = requests.RequestException("Network unreachable")

    result = send_message(session, "@testchannel", "Hello World")
    assert result is False
    assert session.post.call_count == 3
