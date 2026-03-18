from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Expense:
    id: int
    date: str
    amount: float
    category: str
    description: str

    @classmethod
    def create(cls, id: int, amount: float, category: str, description: str) -> "Expense":
        return cls(
            id=id,
            date=datetime.now().strftime("%Y-%m-%d"),
            amount=amount,
            category=category,
            description=description,
        )

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Expense":
        return cls(**data)
