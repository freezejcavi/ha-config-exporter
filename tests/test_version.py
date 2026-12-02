from __future__ import annotations

import os
import unittest
from unittest.mock import patch

from version import runtime_version


class VersionTests(unittest.TestCase):
    def test_build_version(self) -> None:
        with patch.dict(os.environ, {"HA_CONFIG_EXPORTER_VERSION": "0.1.3"}):
            self.assertEqual(runtime_version(), "0.1.3")

    def test_local_development_fallback_when_unset(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(runtime_version(), "dev")

    def test_local_development_fallback_when_blank(self) -> None:
        with patch.dict(os.environ, {"HA_CONFIG_EXPORTER_VERSION": "  "}):
            self.assertEqual(runtime_version(), "dev")

    def test_build_version_is_trimmed(self) -> None:
        with patch.dict(os.environ, {"HA_CONFIG_EXPORTER_VERSION": " 0.1.3 "}):
            self.assertEqual(runtime_version(), "0.1.3")


if __name__ == "__main__":
    unittest.main()
