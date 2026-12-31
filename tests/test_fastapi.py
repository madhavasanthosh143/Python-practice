"""Exercise FastAPI routes without starting a network server."""

import unittest

from fastapi.testclient import TestClient

from integrations.fastapi_app import app


class FastApiRoutesTests(unittest.TestCase):
    def test_health_endpoint(self) -> None:
        response = TestClient(app).get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_greeting_endpoint(self) -> None:
        response = TestClient(app).get("/greet/Xenovex")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Hello, Xenovex!"})


if __name__ == "__main__":
    unittest.main()
