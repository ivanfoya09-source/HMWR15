import asyncio
import websockets
import json

TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJ1c2VybmFtZSI6Ikl2YW4iLCJyb2xlIjoiYWRtaW4iLCJleHAiOjE3ODI0MDc0MjJ9.usS7Tm96gBV5zmmatTf45sg39iS7bq9ZGz7nb45uwdI"

async def chat():
    uri = f"ws://127.0.0.1:8000/ws?token={TOKEN}"

    async with websockets.connect(uri) as ws:
        print("Connected to chat!")

        async def send():
            while True:
                msg = input("You: ")
                await ws.send(json.dumps({"message": msg}))

        async def receive():
            while True:
                data = await ws.recv()
                print(">>", data)

        await asyncio.gather(send(), receive())


asyncio.run(chat())