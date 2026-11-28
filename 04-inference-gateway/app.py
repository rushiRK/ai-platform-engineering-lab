from collections.abc import Callable
from fastapi import FastAPI
from bedrock_provider import GenerationResult

from schemas import InferenceRequest, InferenceResponse

def create_app(generate: Callable[[str], str]) -> FastAPI:
    app = FastAPI(title="Inference Gateway")

    @app.post("/v1/inference")
    def infer(request: InferenceRequest) -> InferenceResponse:
        result = generate(request.prompt)
        return InferenceResponse(
            text=result.text,
            input_tokens=result.input_tokens,
            output_tokens=result.output_tokens,
            stop_reason=result.stop_reason,
        )
    
    return app