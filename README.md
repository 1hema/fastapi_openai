1.python3 -m venv .venv
2.source .venv/bin/activate
3.pip install fastapi uvicorn openai pydantic-settings

# 4. Ensure you have exported the API key:
export OPENAI_API_KEY='your-actual-secret-key-here'

# 5. Run the server (must be in the directory *above* fastapi_app)
uvicorn fastapi_app.main:app --reload

# 6. Execute the corrected cURL command:
curl -X 'POST' \
  'http://127.0.0.1:8000/api/ask-ai' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "prompt": "What are the three laws of robotics?"
}'

If you still wish to use the `/ask-ai/` path, you should change the prefix in `main.py` to `prefix=""` or move the `@app.post` decorator back to `main.py` after the `app = create_app()` line (though keeping it in `routes.py` is better for organization).


