from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.active = {}

    async def connect(self, ws: WebSocket, user: dict):
        await ws.accept()
        self.active[id(ws)] = {
            "ws": ws,
            "user": user
        }

    def disconnect(self, ws: WebSocket):
        self.active.pop(id(ws), None)

    async def broadcast(self, msg: dict):
        for conn in self.active.values():
            await conn["ws"].send_json(msg)