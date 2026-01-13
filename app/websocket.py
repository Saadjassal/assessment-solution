from fastapi import WebSocket

# Shared set of connected clients
connected_clients: set[WebSocket] = set()

async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connected_clients.add(websocket)

    try:
        while True:
            await websocket.receive_text()
    except Exception:
        pass
    finally:
        connected_clients.discard(websocket)
        print(f"Client Disconnected: {websocket.client}")
