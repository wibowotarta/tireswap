# === Stage 68: Профили пользователей ===
# Project: TireSwap
from dataclasses import dataclass, field
from datetime import date


@dataclass
class UserProfile:
    name: str
    email: str
    phone: str
    birth_date: date = None
    preferences: dict = field(default_factory=dict)


class ProfileManager:
    def __init__(self):
        self.profiles: dict = {}
        self.active_profile_id: str = None
        self._counter = 0

    def register(self, name, email, phone, birth_date=None, preferences=None):
        self._counter += 1
        profile_id = f"user_{self._counter}"
        self.profiles[profile_id] = UserProfile(
            name=name,
            email=email,
            phone=phone,
            birth_date=birth_date,
            preferences=preferences or {}
        )
        if self.active_profile_id is None:
            self.active_profile_id = profile_id
        return profile_id

    def activate(self, profile_id):
        if profile_id in self.profiles:
            self.active_profile_id = profile_id
            return True
        return False

    def get_active(self):
        return self.profiles.get(self.active_profile_id)

    def list_profiles(self):
        return list(self.profiles.values())

    def switch_to_first(self):
        if self.profiles:
            first_id = next(iter(self.profiles))
            self.activate(first_id)
