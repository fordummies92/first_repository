from unittest.mock import MagicMock, patch
from agent import run_agent


def test_run_agent_returns_string():
    mock_text = MagicMock()
    mock_text.text = "Risposta di test"
    mock_response = MagicMock()
    mock_response.content = [mock_text]

    with patch("agent.client.messages.create", return_value=mock_response):
        result = run_agent("Ciao")

    assert result == "Risposta di test"
