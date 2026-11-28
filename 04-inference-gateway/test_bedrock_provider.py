import unittest
from unittest.mock import Mock

from bedrock_provider import BedrockProvider, GenerationResult


class BedrockProviderTests(unittest.TestCase):
    def test_generate_sends_prompt_and_returns_text_and_usage(self):
        client = Mock(spec=["converse"])
        client.converse.return_value = {
            "stopReason": "end_turn",
            "output": {
                "message": {
                    "role": "assistant",
                    "content": [{"text": "Deployment succeeded."}],
                }
            },
            "usage": {"inputTokens": 12, "outputTokens": 4, "totalTokens": 16},
        }
        model_id = "amazon.nova-micro-v1:0"
        provider = BedrockProvider(client=client, model_id=model_id)
        prompt = "    Summarize the deployment.\n"

        result = provider.generate(prompt)

        client.converse.assert_called_once_with(
            modelId=model_id,
            messages=[{"role": "user", "content": [{"text": prompt}]}],
            inferenceConfig={"maxTokens": 300},
        )
        self.assertEqual(
            result,
            GenerationResult(
                text="Deployment succeeded.",
                input_tokens=12,
                output_tokens=4,
                stop_reason="end_turn",
            ),
        )