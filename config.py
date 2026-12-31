import os

from dotenv import load_dotenv

load_dotenv()

REQUIRED_ENV_VARS = (
    "AZURE_OPENAI_ENDPOINT",
    "AZURE_OPENAI_API_KEY",
    "AZURE_OPENAI_DEPLOYMENT",
    "AZURE_SEARCH_ENDPOINT",
    "AZURE_SEARCH_KEY",
    "AZURE_SEARCH_INDEX",
    "COSMOS_ENDPOINT",
    "COSMOS_KEY",
    "COSMOS_DB",
    "COSMOS_CONTAINER",
)


def _require_env(name: str) -> str:
    value = os.getenv(name)
    if value is None or not str(value).strip():
        raise RuntimeError(
            f"Missing required environment variable {name}. "
            "Copy .env.example to .env and fill in the values, "
            "or set the variable in your host's secret settings."
        )
    return value.strip()


def _load_required_env() -> dict[str, str]:
    missing = [
        name
        for name in REQUIRED_ENV_VARS
        if not (os.getenv(name) or "").strip()
    ]
    if missing:
        raise RuntimeError(
            "Missing required environment variables: "
            + ", ".join(missing)
            + ". Copy .env.example to .env and fill in each value, "
            "or set them in your host's secret settings."
        )
    return {name: _require_env(name) for name in REQUIRED_ENV_VARS}


_settings = _load_required_env()

AZURE_OPENAI_ENDPOINT = _settings["AZURE_OPENAI_ENDPOINT"]
AZURE_OPENAI_API_KEY = _settings["AZURE_OPENAI_API_KEY"]
AZURE_OPENAI_DEPLOYMENT = _settings["AZURE_OPENAI_DEPLOYMENT"]

AZURE_SEARCH_ENDPOINT = _settings["AZURE_SEARCH_ENDPOINT"]
AZURE_SEARCH_KEY = _settings["AZURE_SEARCH_KEY"]
AZURE_SEARCH_INDEX = _settings["AZURE_SEARCH_INDEX"]

COSMOS_ENDPOINT = _settings["COSMOS_ENDPOINT"]
COSMOS_KEY = _settings["COSMOS_KEY"]
COSMOS_DB = _settings["COSMOS_DB"]
COSMOS_CONTAINER = _settings["COSMOS_CONTAINER"]
