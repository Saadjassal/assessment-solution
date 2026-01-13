from fastapi import FastAPI, WebSocket
import asyncio
from contextlib import asynccontextmanager
from app.models import EventPayload
from app.websocket import websocket_endpoint
from app.events import broadcast_event
from app.heartbeat import heartbeat

@asynccontextmanager
async def lifespan(app: FastAPI):
    asyncio.create_task(heartbeat()) 
    yield  

app = FastAPI(lifespan= lifespan)

@app.websocket("/ws/alerts")
async def ws_alerts(websocket: WebSocket):
    await websocket_endpoint(websocket)
    
@app.post("/generate-event")
async def generate_event(payload : EventPayload):
    await broadcast_event(payload)
    return {"status": "event Broadcasted"}

