import os
from pathlib import Path

from anthropic import Anthropic


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def load_env_file() -> None:
    env_path = PROJECT_ROOT / ".env"
    if not env_path.exists():
        return

    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")

        if key and key not in os.environ:
            os.environ[key] = value


def require_env(name: str) -> str:
    load_env_file()
    value = os.environ.get(name)
    if not value:
        raise SystemExit(f"请先在 .env 里填写 {name}")
    return value


def get_model() -> str:
    load_env_file()
    return os.environ.get("ANTHROPIC_MODEL", "mimo")


def create_client() -> Anthropic:
    return Anthropic(
        api_key=require_env("ANTHROPIC_API_KEY"),
        base_url=require_env("ANTHROPIC_BASE_URL"),
        timeout=30.0,
    )
