from collections.abc import Callable
from fastapi import FastAPI

from schemas import InferenceRequest, InferenceResponse

def create_app(generate: Callable[[str], str]) -> FastAPI:
    app = FastAPI(title="Inference Gateway")

    @app.post("/v1/inference")
    def infer(request: InferenceRequest) -> InferenceResponse:
        text = generate(request.prompt)
        return InferenceResponse(text=text)
    
    return app