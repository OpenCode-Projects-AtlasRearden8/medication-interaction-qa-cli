"""Tests for Medication Interaction QA CLI."""

from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

# Ensure medinteract is importable
sys.path.insert(0, str(Path(__file__).parent.parent))

from medinteract.cli import check_interaction, load_config, main


class TestLoadConfig:
    def test_default_config_when_missing(self, tmp_path, monkeypatch):
        monkeypatch.setattr("medinteract.cli.BASE_DIR", tmp_path)
        config = load_config()
        assert config == {}

    def test_loads_yaml_config(self, tmp_path, monkeypatch):
        config_path = tmp_path / "config.yaml"
        config_path.write_text(
            "endpoint: http://custom:8080/v1\nmodel: mistral\ntemperature: 0.5\n"
        )
        monkeypatch.setattr("medinteract.cli.BASE_DIR", tmp_path)
        config = load_config()
        assert config["endpoint"] == "http://custom:8080/v1"
        assert config["model"] == "mistral"
        assert config["temperature"] == 0.5


class TestCheckInteraction:
    def test_mocks_request_and_returns_content(self, monkeypatch):
        mock_response = MagicMock()
        mock_response.raise_for_status = MagicMock()
        mock_response.json.return_value = {
            "choices": [
                {
                    "message": {
                        "content": "Warfarin and amiodarone interact. Disclaimer: This is educational information only and is not medical advice."
                    }
                }
            ]
        }

        def mock_post(url, json=None, **kwargs):
            assert url == "http://localhost:11434/v1/chat/completions"
            assert json["model"] == "llama3"
            assert "warfarin" in json["messages"][0]["content"].lower()
            assert "amiodarone" in json["messages"][0]["content"].lower()
            return mock_response

        monkeypatch.setattr("medinteract.cli.requests.post", mock_post)

        config = {
            "endpoint": "http://localhost:11434/v1",
            "model": "llama3",
            "temperature": 0.3,
            "max_tokens": 500,
        }
        result = check_interaction(["warfarin", "amiodarone"], "Do they interact?", config)

        assert "warfarin" in result.lower()
        assert "amiodarone" in result.lower()
        assert "disclaimer" in result.lower()
        assert "educational" in result.lower()

    def test_uses_config_defaults(self, monkeypatch):
        mock_response = MagicMock()
        mock_response.raise_for_status = MagicMock()
        mock_response.json.return_value = {
            "choices": [
                {"message": {"content": "Test verdict. Disclaimer: This is educational information only."}}
            ]
        }

        def mock_post(url, json=None, **kwargs):
            assert url == "http://custom:8080/v1/chat/completions"
            assert json["model"] == "mistral"
            return mock_response

        monkeypatch.setattr("medinteract.cli.requests.post", mock_post)

        config = {"endpoint": "http://custom:8080/v1", "model": "mistral"}
        result = check_interaction(["drug1", "drug2"], "Question?", config)
        assert "test verdict" in result.lower()

    def test_raises_on_http_error(self, monkeypatch):
        def mock_post(url, json=None, **kwargs):
            raise Exception("Connection refused")

        monkeypatch.setattr("medinteract.cli.requests.post", mock_post)

        with pytest.raises(Exception, match="Connection refused"):
            check_interaction(["drug1"], "Question?", {})

    def test_prompt_includes_disclaimer_instruction(self, monkeypatch):
        captured = {}

        def mock_post(url, json=None, **kwargs):
            captured["prompt"] = json["messages"][0]["content"]
            mock_response = MagicMock()
            mock_response.raise_for_status = MagicMock()
            mock_response.json.return_value = {
                "choices": [{"message": {"content": "Mock response."}}]
            }
            return mock_response

        monkeypatch.setattr("medinteract.cli.requests.post", mock_post)

        config = {"endpoint": "http://test", "model": "test", "temperature": 0.3, "max_tokens": 500}
        check_interaction(["warfarin", "lisinopril"], "Do they interact?", config)

        assert captured["prompt"] is not None
        assert "Disclaimer:" in captured["prompt"]
        assert "educational information only" in captured["prompt"]
        assert "warfarin" in captured["prompt"].lower()
        assert "lisinopril" in captured["prompt"].lower()


class TestMainCLI:
    def test_help_exits_zero(self, capsys):
        with pytest.raises(SystemExit) as exc:
            main(["--help"])
        assert exc.value.code == 0

    def test_missing_args_exits_nonzero(self, capsys):
        with pytest.raises(SystemExit) as exc:
            main(["--meds", "drug1"])
        assert exc.value.code != 0

    def test_interactive_mode_requires_input(self, monkeypatch, capsys):
        monkeypatch.setattr("builtins.input", lambda prompt: "")
        with pytest.raises(SystemExit) as exc:
            main(["--interactive"])
        assert exc.value.code != 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])