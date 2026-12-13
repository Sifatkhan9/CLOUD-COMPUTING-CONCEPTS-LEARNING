"""Automated unit tests for Cloud Status Microservice."""

import unittest
from app import get_service_info, get_health_status


class TestCloudStatusService(unittest.TestCase):
    def test_service_info_fields(self) -> None:
        info = get_service_info()
        self.assertEqual(info["service"], "cloud-status-service")
        self.assertEqual(info["status"], "running")
        self.assertEqual(info["version"], "1.1.0")
        self.assertIn("environment", info)

    def test_health_status_payload(self) -> None:
        health = get_health_status()
        self.assertEqual(health["status"], "healthy")
        self.assertEqual(health["checks"]["application"], "ok")
        self.assertEqual(health["checks"]["dependencies"], "ok")


if __name__ == "__main__":
    unittest.main()
