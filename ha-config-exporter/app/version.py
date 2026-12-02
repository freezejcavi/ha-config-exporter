from __future__ import annotations

import os


def runtime_version() -> str:
    """Read the built App version, falling back only for local development."""
    return os.environ.get("HA_CONFIG_EXPORTER_VERSION", "").strip() or "dev"
