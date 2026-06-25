from auth.jwt import decode_token

def get_current_user_from_token(token: str):
    payload = decode_token(token)
    if not payload:
        return None

    return {
        "user_id": payload["user_id"],
        "username": payload["username"],
        "role": payload.get("role", "user")
    }