"""Smoke check — proves the local product runs without live APIs."""

from __future__ import annotations

import sys

from provepr import __version__
from provepr.config import (
    CONNECT_KEYS,
    GEMINI_KEYS,
    SLACK_KEYS,
    gemini_key_present,
    load_env,
    project_root,
    status_for_keys,
)


def _print_key_group(title: str, keys: tuple[str, ...]) -> None:
    print(f"\n{title}")
    for item in status_for_keys(keys):
        mark = "SET" if item.present else "missing"
        print(f"  [{mark}] {item.name}")


def run_smoke() -> int:
    root = project_root()
    env_path = load_env()

    print("=== ProvePR — AI PR Reviewer — Smoke ===")
    print(f"Package version : {__version__}")
    print(f"Project root    : {root}")
    print(f"Python          : {sys.version.split()[0]}")
    if env_path:
        print(f".env            : found at {env_path} (values never printed)")
    else:
        print(".env            : not found yet — copy .env.example to .env when ready")

    _print_key_group("GitHub + Jira keys:", CONNECT_KEYS)
    _print_key_group("Gemini for Hermes keys:", GEMINI_KEYS)
    if gemini_key_present() and not status_for_keys(GEMINI_KEYS)[0].present:
        print("  [SET] GEMINI_API_KEY (alias — OK for Hermes)")
    _print_key_group("Slack keys:", SLACK_KEYS)

    print("\n=== OK ===")
    print("Next: python -m provepr connect | fetch")
    print("You do NOT need any keys for this check to pass.")
    return 0
