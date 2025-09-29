import openai
# The relative import requires your module to be installed or accessible
from fastapi_app.config.settings import settings 

# Set the API key
openai.api_key = settings.OPENAI_API_KEY

def ask_openai(prompt: str) -> str:
    """Send a prompt to OpenAI and return the response text."""
    try:
        response = openai.Completion.create(
           # model="gpt-3.5-turbo-instruct",
            model="gpt-4o-mini",   # ✅ Cheapest + newest model
            prompt=prompt,
            max_tokens=200
        )
        return response.choices[0].text.strip()
    except Exception as e:
        # In a production app, you might raise an HTTPException here.
        print(f"OpenAI API Error: {e}")
        return "Sorry, I couldn't connect to the AI service."
