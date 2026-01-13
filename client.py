import asyncio
import websockets
import json

async def listen():
    uri = "ws://127.0.0.1:8000/ws/alerts"
    async with websockets.connect(uri) as websocket:
        print("Connected to security alerts")
        
        while True:
            message = await websocket.recv()
            print("ALERT: ", json.loads(message))
            
asyncio.run(listen())