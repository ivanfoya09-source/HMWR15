from datetime import datetime, timedelta
from moderation.logger import ModLogger


class ModerationManager:
    def __init__(self):
        self.banned = set()
        self.muted = {}
        self.warnings = {}
        self.log = ModLogger()

    def has_permission(self, role: str):
        return role in ["moderator", "admin"]

    def is_banned(self, user_id):
        return user_id in self.banned

    def ban(self, user_id, by_user):
        self.banned.add(user_id)
        self.log.log(f"{by_user['username']} banned {user_id}")

    def kick(self, user_id, by_user, manager=None):
        self.log.log(f"{by_user['username']} kicked {user_id}")

        if manager:
            self.disconnect_by_user_id(user_id, manager)

    def warn(self, user_id, by_user):
        self.warnings[user_id] = self.warnings.get(user_id, 0) + 1
        self.log.log(f"{by_user['username']} warned {user_id}")

    def mute(self, user_id, minutes, by_user):
        self.muted[user_id] = datetime.utcnow() + timedelta(minutes=minutes)
        self.log.log(f"{by_user['username']} muted {user_id} for {minutes} min")

    def is_muted(self, user_id):
        if user_id not in self.muted:
            return False
        return datetime.utcnow() < self.muted[user_id]

    def disconnect_by_user_id(self, user_id: int, manager):
        for conn_id, conn in list(manager.active.items()):
            if conn["user"]["user_id"] == user_id:
                try:
                    import asyncio
                    asyncio.create_task(conn["ws"].close(code=1008))
                except:
                    pass

                manager.disconnect(conn["ws"])