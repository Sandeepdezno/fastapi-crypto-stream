import asyncio
import json
import random
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ConnectionManager:
    def __init__(self):
        
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        print("New Client Connected!")

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
        print("Client Disconnected")

    async def broadcast(self, message: str):
    
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

# --- The WebSocket Endpoint ---
@app.websocket("/ws/crypto")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # 1. Simulate getting a live price (In real life, fetch from API)
            price = 95000 + random.randint(-500, 500)
            data = {"coin": "BTC", "price": price}
            
            # 2. Send it to the React Client
            await manager.broadcast(json.dumps(data))
            
            # 3. Wait 1 second before the next update
            await asyncio.sleep(1)
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)
