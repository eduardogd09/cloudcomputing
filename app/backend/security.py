from __future__ import annotations

import time
from dataclasses import dataclass

import bcrypt


MAX_ATTEMPTS = 5
LOCK_SECONDS = 60


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))
    except ValueError:
        return False


@dataclass
class AttemptState:
    attempts: int = 0
    locked_until: float = 0


class LoginRateLimiter:
    def __init__(self) -> None:
        self._attempts: dict[str, AttemptState] = {}

    def _key(self, ip: str, email: str) -> str:
        return f"{ip.strip()}:{email.strip().lower()}"

    def is_blocked(self, ip: str, email: str) -> tuple[bool, int]:
        state = self._attempts.get(self._key(ip, email))
        if not state:
            return False, 0
        remaining = int(state.locked_until - time.time())
        if remaining > 0:
            return True, remaining
        if state.locked_until:
            self._attempts.pop(self._key(ip, email), None)
        return False, 0

    def register_failure(self, ip: str, email: str) -> tuple[bool, int]:
        key = self._key(ip, email)
        state = self._attempts.setdefault(key, AttemptState())
        state.attempts += 1
        if state.attempts >= MAX_ATTEMPTS:
            state.attempts = 0
            state.locked_until = time.time() + LOCK_SECONDS
            return True, LOCK_SECONDS
        return False, 0

    def clear(self, ip: str, email: str) -> None:
        self._attempts.pop(self._key(ip, email), None)
