import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RequestFlowTests(unittest.TestCase):
    def invoke(self, request, exit_code=0):
        raw = request if isinstance(request, str) else json.dumps(request)
        result = subprocess.run([sys.executable, "-m", "app"], input=raw, text=True, capture_output=True, cwd=ROOT, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}, timeout=5)
        self.assertEqual(result.returncode, exit_code, result.stderr)
        self.assertEqual(result.stderr, "")
        response = json.loads(result.stdout)
        self.assertEqual(response["headers"], {"content-type": "application/json"})
        return response

    def request(self, **changes):
        return {"method": "GET", "path": "/tasks", "query": {"owner": "team-a"}, **changes}

    def test_main_path(self):
        result = self.invoke(self.request())
        self.assertEqual(result["status"], 200)
        self.assertEqual(result["body"]["items"], [{"id": "T01", "title": "检查灯塔"}, {"id": "T04", "title": "整理索引"}])

    def test_other_owner(self):
        result = self.invoke(self.request(query={"owner": "team-b"}))
        self.assertEqual(result["status"], 200)
        self.assertEqual([r["id"] for r in result["body"]["items"]], ["T03"])

    def test_missing_owner(self):
        self.assertEqual(self.invoke(self.request(query={})) ["status"], 400)

    def test_unknown_owner(self):
        self.assertEqual(self.invoke(self.request(query={"owner": "unknown"}))["status"], 400)

    def test_extra_query(self):
        self.assertEqual(self.invoke(self.request(query={"owner": "team-a", "all": "yes"}))["status"], 400)

    def test_route_and_method(self):
        self.assertEqual(self.invoke(self.request(path="/missing"))["status"], 404)
        self.assertEqual(self.invoke(self.request(method="POST"))["status"], 405)

    def test_malformed_json(self):
        self.assertEqual(self.invoke("{", 2)["status"], 400)

    def test_bad_request_shape(self):
        self.assertEqual(self.invoke(self.request(query=[]), 2)["status"], 400)


if __name__ == "__main__":
    unittest.main()
