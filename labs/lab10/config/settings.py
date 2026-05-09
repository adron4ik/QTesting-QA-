"""Активне середовище: TEST_ENV=dev|staging|prod (за замовчуванням dev)."""

import os
from importlib import import_module

DEFAULT_TIMEOUT_MS = 30_000


def active_env_module():
    env = os.environ.get("TEST_ENV", "dev").strip().lower()
    if env not in ("dev", "staging", "prod"):
        env = "dev"
    return import_module(f"config.environments.{env}")


_mod = active_env_module()
BASE_URL = getattr(_mod, "BASE_URL", "https://demo.playwright.dev/todomvc/")
APP_NAME = getattr(_mod, "APP_NAME", "App")
