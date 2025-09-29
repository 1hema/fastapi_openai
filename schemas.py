from pydantic import BaseModel

class PromptInput(BaseModel):
    """Schema for the user's input prompt."""
    prompt: str
