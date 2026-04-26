"""client モジュールのテスト。"""

from unittest.mock import MagicMock, patch

from src.app.client import chat, create_client


def test_create_client():
    with patch("src.app.client.anthropic.Anthropic") as mock:
        client = create_client()
        mock.assert_called_once()
        assert client is not None


def test_chat():
    mock_response = MagicMock()
    mock_block = MagicMock()
    mock_block.text = "Hello!"
    mock_response.content = [mock_block]

    with patch("src.app.client.anthropic.Anthropic") as mock_cls:
        mock_cls.return_value.messages.create.return_value = mock_response
        result = chat("Hi")
        assert result == "Hello!"
