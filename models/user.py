from dataclasses import dataclass

@dataclass
class User:
    username: str
    email: str
    preferences: dict[str, str]