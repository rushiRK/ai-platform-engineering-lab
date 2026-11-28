from dataclasses import dataclass

@dataclass(frozen=True)
class GenerationResult:
    text: str
    input_tokens: int
    output_tokens: int
    stop_reason: str

class BedrockProvider:
    def __init__(self, client, model_id: str):
        self.client = client
        self.model_id = model_id

    def generate(self, prompt: str) -> GenerationResult:
        response = self.client.converse(
            modelId=self.model_id,
            messages=[
                {"role": "user", "content": [{"text": prompt}]},
            ],
            inferenceConfig={"maxTokens": 300},
        )

        stop_reason = response["stopReason"]
        if stop_reason != "end_turn":
            raise ValueError(f"Incomplete or unexpected generation: {stop_reason}")

        blocks = response["output"]["message"]["content"]
        text = "".join(block["text"] for block in blocks if "text" in block)
        if not text.strip():
            raise ValueError("Bedrock returned no answer text")
        usage = response["usage"]
        return GenerationResult(
            text=text,
            input_tokens=usage["inputTokens"],
            output_tokens=usage["outputTokens"],
            stop_reason=stop_reason,
        )