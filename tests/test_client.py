import pytest

from longcat_app import client


def test_chat_with_longcat_requires_api_key(monkeypatch):
    monkeypatch.setattr(client, "API_KEY", "")
    with pytest.raises(RuntimeError):
        client.chat_with_longcat("hello")


def test_chat_with_longcat_success(monkeypatch):
    monkeypatch.setattr(client, "API_KEY", "test_key")
    monkeypatch.setattr(client, "API_BASE", "https://api.example.com")

    class FakeResponse:
        def raise_for_status(self):
            return None

        def json(self):
            return {"ok": True}

    def fake_post(url, headers, json, timeout):
        assert url == "https://api.example.com/openai/v1/chat/completions"
        assert headers["Authorization"] == "Bearer test_key"
        assert json["messages"][0]["content"] == "hello"
        assert timeout == 60
        return FakeResponse()

    monkeypatch.setattr(client.requests, "post", fake_post)

    assert client.chat_with_longcat("hello") == {"ok": True}
