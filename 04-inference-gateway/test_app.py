import unittest
from unittest.mock import Mock

from fastapi.testclient import TestClient

from app import create_app
from bedrock_provider import GenerationResult

class InferenceRouteTests(unittest.TestCase):
    def test_blank_prompt_returns_422_without_calling_provider(self):
        generate = Mock()

        with TestClient(create_app(generate)) as client:
            response = client.post("/v1/inference", json={"prompt": " \t\n"})

        self.assertEqual(response.status_code, 422)
        generate.assert_not_called()

    def test_valid_prompt_is_forwarded_once_and_returns_provider_text(self):
        generate = Mock(return_value=GenerationResult(
            text="A short summary.",
            input_tokens=12,
            output_tokens=4,
            stop_reason="end_turn",
        ))
        prompt = "    Summarize this incident.\n"

        with TestClient(create_app(generate)) as client:
            response = client.post("/v1/inference", json={"prompt": prompt})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
                "text": "A short summary.",
                "input_tokens": 12,
                "output_tokens": 4,
                "stop_reason": "end_turn",
            })
        generate.assert_called_once_with(prompt)