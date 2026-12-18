import json
import threading
import urllib.error
import urllib.request
import unittest
from http.server import ThreadingHTTPServer

import server


class ServerApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.httpd.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        cls.thread.join(timeout=5)

    def setUp(self):
        with server.state_lock:
            server.latest_agents = list(server.DEMO_AGENTS)

    def request_json(self, path, data=None):
        body = None if data is None else json.dumps(data).encode("utf-8")
        request = urllib.request.Request(
            f"{self.base_url}{path}",
            data=body,
            headers={"Content-Type": "application/json"},
            method="GET" if data is None else "POST",
        )
        try:
            response = urllib.request.urlopen(request, timeout=5)
        except urllib.error.HTTPError as error:
            response = error
        with response:
            return response.status, json.loads(response.read().decode("utf-8"))

    def test_homepage_serves_the_dashboard(self):
        with urllib.request.urlopen(self.base_url, timeout=5) as response:
            body = response.read().decode("utf-8")

        self.assertEqual(response.status, 200)
        self.assertIn("Offivo", body)

    def test_config_endpoint_returns_json(self):
        status, config = self.request_json("/api/config")

        self.assertEqual(status, 200)
        self.assertIn("mode", config)
        self.assertIn("enable_sse", config)

    def test_agents_endpoint_returns_demo_state(self):
        status, agents = self.request_json("/api/agents")

        self.assertEqual(status, 200)
        self.assertIsInstance(agents, list)
        self.assertEqual(agents[0]["id"], "orchestrator")

    def test_webhook_updates_the_agent_snapshot(self):
        status, result = self.request_json(
            "/webhook/agents",
            {"agents": [{"id": "test-agent", "name": "Test Agent"}]},
        )

        self.assertEqual(status, 200)
        self.assertEqual(result, {"ok": True, "count": 1})
        _, agents = self.request_json("/api/agents")
        self.assertEqual(agents[0]["id"], "test-agent")


if __name__ == "__main__":
    unittest.main()
