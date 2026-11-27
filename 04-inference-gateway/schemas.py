from pydantic import BaseModel, ConfigDict, Field, field_validator

class InferenceRequest(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid",)
    
    prompt: str = Field(max_length=8000, description="Prompt for inference request")

    @field_validator("prompt")
    @classmethod
    def reject_blank_prompt(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("prompt must contain non-whitespace text")
        return value

class InferenceResponse(BaseModel):
    text: str
    input_tokens: int
    output_tokens: int
    stop_reason: str