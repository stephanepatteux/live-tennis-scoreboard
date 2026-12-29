"""The local .env file must reach the process environment."""

import os
from pathlib import Path

from app import envfile


def test_load_local_env_reads_key(tmp_path, monkeypatch):
    env_path = tmp_path / ".env"
    env_path.write_text("LIVE_TENNIS_API_KEY=from-dotenv-test\n", encoding="utf-8")
    monkeypatch.setattr(envfile, "ENV_PATH", env_path)
    monkeypatch.delenv("LIVE_TENNIS_API_KEY", raising=False)

    envfile.load_local_env()

    assert os.environ["LIVE_TENNIS_API_KEY"] == "from-dotenv-test"


def test_load_local_env_does_not_override_existing(tmp_path, monkeypatch):
    env_path = tmp_path / ".env"
    env_path.write_text("LIVE_TENNIS_API_KEY=from-file\n", encoding="utf-8")
    monkeypatch.setattr(envfile, "ENV_PATH", env_path)
    monkeypatch.setenv("LIVE_TENNIS_API_KEY", "from-shell")

    envfile.load_local_env()

    assert os.environ["LIVE_TENNIS_API_KEY"] == "from-shell"


def test_missing_env_file_is_fine(tmp_path, monkeypatch):
    monkeypatch.setattr(envfile, "ENV_PATH", Path(tmp_path / "missing.env"))
    envfile.load_local_env()
