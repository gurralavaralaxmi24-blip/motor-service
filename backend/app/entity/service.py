from dataclasses import dataclass

@dataclass
class Service:
    name: str
    price: int
    id: int = None