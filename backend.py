import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
import logging
import random
import time
from typing import List, Dict

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("SupportChatbot")

app = FastAPI(title="Internee.pk Support API")

# Mount static files
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Support Intelligence Engine
class SupportEngine:
    def __init__(self):
        self.intents = {
            "greeting": {
                "keywords": ["hello", "hi", "hey", "start"],
                "responses": ["Hello! I am your Internee.pk AI Assistant. How can I help you today?", "Hi there! Ready to assist with your internship queries."]
            },
            "affirmation": {
                "keywords": ["yes", "yeah", "yep", "sure", "ok"],
                "responses": ["Great! Please tell me specifically what you need help with (Certificates, Tasks, or Technical issues).", "Excellent. I'm ready—what's on your mind?"]
            },
            "thanks": {
                "keywords": ["thanks", "thank you", "thx", "awesome"],
                "responses": ["You're very welcome! Let me know if you need anything else.", "Happy to help! Good luck with your internship."]
            },
            "certificate": {
                "keywords": ["certificate", "letter", "completion", "earn"],
                "responses": ["Certificates are issued within 7 days of task completion and mentor approval. You can download them from your dashboard.", "Once your final task is verified, your certificate will be automatically generated."]
            },
            "technical": {
                "keywords": ["error", "bug", "issue", "login", "broken", "run"],
                "responses": ["I'm sorry to hear you're facing technical issues. Please clear your cache or try a different browser. If the issue persists, contact support@internee.pk.", "Please ensure all dependencies are installed using 'pip install -r requirements.txt'."]
            },
            "task": {
                "keywords": ["task", "assignment", "deadline", "submit"],
                "responses": ["Tasks should be submitted via the portal. Make sure to include your GitHub repository link.", "Deadlines are flexible but consistent progress is recommended for successful completion."]
            }
        }

    def get_response(self, message: str):
        message = message.lower()
        for intent, data in self.intents.items():
            if any(kw in message for kw in data["keywords"]):
                return random.choice(data["responses"])
        
        return "That's an interesting query! Let me connect you with a mentor, or could you please rephrase your question regarding certificates, tasks, or technical issues?"

engine = SupportEngine()

class ChatMessage(BaseModel):
    text: str

@app.get("/")
async def read_index():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")

@app.post("/chat")
async def chat(msg: ChatMessage):
    try:
        # Artificial delay for realism
        time.sleep(0.5)
        response = engine.get_response(msg.text)
        return {"response": response}
    except Exception as e:
        logger.error(f"Chat Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8005)
