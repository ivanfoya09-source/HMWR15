import jwt
from datetime import datetime, timedelta
from core.config import SECRET_KEY, ALGORITHM


def create_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(hours=2)
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str):
    try:
        return jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        print("TOKEN EXPIRED")
        return None
    except jwt.InvalidTokenError as e:
        print("INVALID TOKEN:", e)
        return None