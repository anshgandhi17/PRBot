from fastapi import FastAPI, Request
from dotenv import load_dotenv
load_dotenv()  # loads .env variables
from handlers.webhook_handler import handle_webhook

app = FastAPI()

@app.post("/webhook")
async def github_webhook(request: Request):
    payload = await request.json()
    await handle_webhook(payload)
    return {"status": "received"}
    return abcdefghijklasndsja
