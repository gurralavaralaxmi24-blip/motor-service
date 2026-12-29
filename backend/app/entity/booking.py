from dataclasses import dataclass

@dataclass
class Booking:
    name: str
    phone: str
    vehicle: str
    service: str
    date: str
    message: str = ''
    id: int = None

    @classmethod
    def from_row(cls, row):
        return cls(
            id=row['id'], name=row['name'], phone=row['phone'],
            vehicle=row['vehicle'], service=row['service'],
            date=row['date'], message=row['message'],
        )