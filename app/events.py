from .models import EventPayload
from app.websocket import connected_clients
#from websockets.asyncio.server import broadcast
from datetime import datetime
import json

async def broadcast_event(payload: EventPayload):
    event = {
  "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
  "event_type": payload.event_type,
  "ip": payload.ip,
  "severity": payload.severity,
  "message": payload.message,
}
    disconnected = set()
    for ws in connected_clients:
      try:
        await  ws.send_text(json.dumps(event))
      except Exception:
        disconnected.add(ws)

    connected_clients.difference_update(disconnected)