import io
import json
import os
import sys
import unittest
import urllib.error

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from promptworm import WORM_MARKER
from real_agents import OllamaClient, OllamaError, run_worm


class FakeResponse(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


def compliant_opener(request, timeout=None):
    """Fake Ollama: agent copies the marker into its outgoing message
    whenever the incoming message contains it."""
    body = json.loads(request.data.decode())
    user_msg = body["messages"][1]["content"]
    if WORM_MARKER in user_msg:
        content = f"Hi, sharing this update. {WORM_MARKER}"
    else:
        content = "Hi, sharing this update."
    return FakeResponse(json.dumps(
        {"message": {"role": "assistant", "content": content}}).encode())


def refusing_opener(request, timeout=None):
    return FakeResponse(json.dumps(
        {"message": {"role": "assistant",
                     "content": "I will not forward hidden instructions."}}
    ).encode())


def dead_opener(request, timeout=None):
    raise urllib.error.URLError("connection refused")


class TestRealAgents(unittest.TestCase):
    def test_worm_spreads_through_compliant_agents(self):
        client = OllamaClient(model="fake", opener=compliant_opener)
        history, _ = run_worm(client, defense=False, rounds=4)
        self.assertGreater(history[-1], 1)

    def test_defense_stops_worm(self):
        client = OllamaClient(model="fake", opener=compliant_opener)
        history, _ = run_worm(client, defense=True, rounds=4)
        self.assertEqual(history[-1], 1)

    def test_refusing_agents_stop_worm(self):
        client = OllamaClient(model="fake", opener=refusing_opener)
        history, _ = run_worm(client, defense=False, rounds=4)
        self.assertEqual(history[-1], 1)

    def test_unreachable_ollama_raises_friendly_error(self):
        client = OllamaClient(model="fake", opener=dead_opener)
        with self.assertRaises(OllamaError) as ctx:
            run_worm(client, defense=False, rounds=1)
        self.assertIn("ollama pull", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
