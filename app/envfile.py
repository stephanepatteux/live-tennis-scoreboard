"""Load the untracked .env file into the process environment.

The board reads LIVE_TENNIS_API_KEY and the other settings from os.environ.
A value that is already set in the environment wins, so Docker and a host
shell can still override the file.
"""

from pathlib import Path

from dotenv import load_dotenv

ENV_PATH = Path(__file__).resolve().parents[1] / ".env"


def load_local_env() -> None:
    load_dotenv(ENV_PATH, override=False)
