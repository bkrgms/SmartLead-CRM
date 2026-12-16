from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, ConfigDict

import database
from classifier import classify

ROOT = Path(__file__).parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.init_db()
    yield


app = FastAPI(title="SmartLead CRM", version="1.0.0", lifespan=lifespan)
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")


class MessageEvent(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')
    channel: Literal['instagram', 'whatsapp']
    message_id: str = Field(min_length=1, max_length=200)
    sender_id: str = Field(min_length=1, max_length=200)
    text: str = Field(min_length=1, max_length=4000)


class StatusUpdate(BaseModel):
    status: Literal['new', 'in_progress', 'resolved']


@app.get('/', include_in_schema=False)
def dashboard():
    return FileResponse(ROOT / 'static' / 'index.html')


@app.post('/webhooks/demo')
def receive_message(event: MessageEvent): #gelen json doğrula
    category = classify(event.text) # mesajın kategorisi
    created = database.save_message(event, category)#veritabanı kaydet 
    return {'received': True, 'duplicate': not created} # return json


@app.get('/api/messages')
def get_messages():
    return database.list_messages()


@app.patch('/api/messages/{message_id}/status')
def change_status(message_id: int, body: StatusUpdate):
    if not database.update_status(message_id, body.status):
        raise HTTPException(status_code=404, detail='Message not found')
    return {'updated': True}
