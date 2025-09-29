# fastapi/api/routes.py
from fastapi import APIRouter
from fastapi_app.schemas import PromptInput
from fastapi_app.openai_client.client import ask_openai

router = APIRouter()

@router.get("/health")
async def health_check():
    return {"status": "ok"}

@router.post("/ask-ai")
def get_openai_response(input: PromptInput):
    """
    Accepts a user prompt and returns the generated response from OpenAI.
    This endpoint will be accessible at /api/ask-ai
    """
    # Extract the prompt string from the validated Pydantic object
    user_prompt = input.prompt
    
    # Call the function from your client.py
    ai_response = ask_openai(prompt=user_prompt)
    
    # Return the response as a dictionary
    return {"user_prompt": user_prompt, "ai_response": ai_response}
