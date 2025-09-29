from fastapi import FastAPI
from fastapi_app.api.routes import router as api_router
# This import verifies that settings are available, ensuring the API key is loaded
from fastapi_app.config.settings import settings 

def create_app() -> FastAPI:
    """Initializes and configures the FastAPI application."""
    app = FastAPI(
        title="My FastAPI + OpenAI Project",
        description="A FastAPI app with modular structure",
        version="1.0.0"
    )

    # Include API routes with a prefix. 
    # This means the /ask-ai route in routes.py is now accessible at /api/ask-ai
    app.include_router(api_router, prefix="/api")

    # Basic root endpoint for health check
    @app.get("/")
    def read_root():
        return {"message": "Use /api/ask-ai to post a prompt."}

    return app

# Initialize the application instance
app = create_app()
