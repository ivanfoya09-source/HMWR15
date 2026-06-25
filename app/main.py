from fastapi import FastAPI, WebSocket
import uvicorn

from websocket.endpoint import websocket_endpoint
from auth.jwt import create_token

app = FastAPI()


@app.websocket("/ws")
async def ws(websocket: WebSocket):
    await websocket_endpoint(websocket)


@app.get("/token")
def get_token():
    return {
        "token": create_token({
            "user_id": 1,
            "username": "Ivan",
            "role": "admin"
        })
    }


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)