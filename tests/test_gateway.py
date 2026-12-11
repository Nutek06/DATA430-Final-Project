import unittest
import urllib.request
import urllib.error
import json


GATEWAY_URL = "http://localhost:10000"


class TestGateway(unittest.TestCase):

    def test_gateway_health(self):
        url = GATEWAY_URL + "/health"

        with urllib.request.urlopen(url, timeout=10) as response:
            self.assertEqual(response.status, 200)

            data = json.loads(response.read().decode("utf-8"))
            self.assertEqual(data["status"], "healthy")

    def test_gateway_backend_instance(self):
        url = GATEWAY_URL + "/health"

        with urllib.request.urlopen(url, timeout=10) as response:
            instance = response.headers.get("X-Backend-Instance")

            self.assertIn(instance, ["backend-1", "backend-2"])


if __name__ == "__main__":
    unittest.main(verbosity=2)