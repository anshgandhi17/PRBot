from fastapi import FastAPI, Request
# from handlers.webhook_handler import handle_webhook
from dotenv import load_dotenv
from handlers.webhook_handler import handle_webhook
load_dotenv()  # loads .env variables

app = FastAPI()

@app.post("/webhook")
async def github_webhook(request: Request):
    payload = await request.json()
    await handle_webhook(payload)
    return {"status": "received"}
