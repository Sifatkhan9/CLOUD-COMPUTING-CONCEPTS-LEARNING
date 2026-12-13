"""Automated unit tests for Cloud Status Microservice."""

import unittest
from app import get_service_info


class TestCloudStatusService(unittest.TestCase):
    def test_service_info_fields(self) -> None:
        info = get_service_info()
        self.assertEqual(info["service"], "cloud-status-service")
        self.assertEqual(info["status"], "running")
        self.assertIn("version", info)
        self.assertIn("environment", info)


if __name__ == "__main__":
    unittest.main()
