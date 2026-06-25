from fastapi import WebSocket, status
from auth.user import get_current_user_from_token
from websocket.manager import ConnectionManager
from moderation.manager import ModerationManager
from moderation.filter import filter_text

manager = ConnectionManager()
mod = ModerationManager()


async def websocket_endpoint(ws: WebSocket):
    token = ws.query_params.get("token")

    user = get_current_user_from_token(token)

    if not user:
        await ws.close(code=status.WS_1008_POLICY_VIOLATION)
        return

    if mod.is_banned(user["user_id"]):
        await ws.close(code=status.WS_1008_POLICY_VIOLATION)
        return

    await manager.connect(ws, user)

    try:
        while True:
            data = await ws.receive_json()
            msg = data.get("message", "")

            if mod.is_muted(user["user_id"]):
                await ws.send_json({"error": "You are muted"})
                continue

            msg = filter_text(msg)


            if msg.startswith("/"):
                if not mod.has_permission(user["role"]):
                    await ws.send_json({"error": "No permission"})
                    continue

                parts = msg.split()
                cmd = parts[0]

                if cmd == "/ban":
                    mod.ban(int(parts[1]), user)

                elif cmd == "/kick":
                    mod.kick(int(parts[1]), user, manager)

                elif cmd == "/warn":
                    mod.warn(int(parts[1]), user)

                elif cmd == "/mute":
                    mod.mute(int(parts[1]), int(parts[2]), user)

                continue

            await manager.broadcast({
                "user": user["username"],
                "text": msg
            })

    except Exception as e:
        print("WS ERROR:", e)
        manager.disconnect(ws)