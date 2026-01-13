import asyncio
import json
from app.websocket import connected_clients

async def heartbeat():
    while True:
        await asyncio.sleep(10)
        disconnected = set()
        for ws in connected_clients:
            try:
                await ws.send_text(json.dumps({"type": "ping"}))
            except Exception:
                disconnected.add(ws)
        connected_clients.difference_update(disconnected)
