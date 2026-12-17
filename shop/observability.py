"""Challenge 1 · The connection to your observability service.

The shop calls only these three functions. It does not know which service you use.
Read the keys from environment variables (file .env). Never write a key in the code.
"""
from __future__ import annotations

import logging
import os
from urllib.parse import quote

import requests
from dotenv import load_dotenv

load_dotenv()

# Write the name of your service, as `make draw` gives it. Example: "PostHog".
SERVICE = "Honeycomb"
logger = logging.getLogger(__name__)


def track(event: str, user_id: str, properties: dict) -> None:
    """Send one event of the user `user_id`, with its properties."""
    api_key = os.getenv("HONEYCOMB_API_KEY") or os.getenv("OBSERVABILITY_KEY")

    dataset = os.getenv("HONEYCOMB_DATASET", "cestia")
    host = os.getenv("OBSERVABILITY_HOST") or "https://api.eu1.honeycomb.io"
    url = f"{host.rstrip('/')}/1/events/{quote(dataset, safe='')}"
    payload = {**properties, "event": event, "user_id": user_id}

    try:
        response = requests.post(
            url,
            headers={"X-Honeycomb-Team": api_key},
            json=payload,
            timeout=2,
        )
        response.raise_for_status()
    except requests.RequestException:
        logger.exception("Could not send event to Honeycomb")


def capture_error(error: Exception, user_id: str, properties: dict) -> None:
    """Send one error (exception) that occurred during a request of the user `user_id`."""
    # TODO


def flush() -> None:
    """Make sure that all the events are sent. The programs call it before they stop."""
    # TODO
