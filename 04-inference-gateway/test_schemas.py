import unittest

from pydantic import ValidationError
from schemas import InferenceRequest


class InferenceRequestTests(unittest.TestCase):
    def test_preserves_prompt_exactly(self):
        prompt="    return result\n"
        self.assertEqual(InferenceRequest(prompt=prompt).prompt, prompt)

    def test_prompt_length_boundary(self):
        prompt_limit = "x" * 8000
        self.assertEqual(InferenceRequest(prompt=prompt_limit).prompt, prompt_limit)

        with self.assertRaises(ValidationError):
            InferenceRequest(prompt="x" * 8001) 

    def test_rejects_invalid_payloads(self):
        cases = [
            ("missing prompt", {}),
            ("empty prompt", {"prompt": ""}),
            ("whitespace only", {"prompt": " \t\n"}),
            ("non-string", {"prompt": 123}),
            ("extra field", {"prompt": "hello", "model": "other"}),
        ]

        for label, payload in cases:
            with self.subTest(case=label):
                with self.assertRaises(ValidationError):
                    InferenceRequest.model_validate(payload)