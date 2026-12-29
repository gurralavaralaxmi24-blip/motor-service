from dataclasses import dataclass

@dataclass
class Admin:
    username: str
    password: str
    id: int = None