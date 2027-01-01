from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


@dataclass(frozen=True)
class Expense:
    description: str
    amount: Decimal
    category: str
    expense_date: date | str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    id: int | None = field(default=None, repr=False)

    def __post_init__(self) -> None:
        self._validate_description()
        self._validate_amount()
        self._validate_category()

    def _validate_description(self) -> None:
        if not isinstance(self.description, str):
            raise TypeError("Description must be a string.")
        
        cleaned = self.description.strip()
        if not cleaned:
            raise ValueError("Description cannot be empty.")
        
        object.__setattr__(self, "description", cleaned)

    def _validate_amount(self) -> None:
        if isinstance(self.amount, bool):
            raise TypeError("Amount cannot be a boolean.")
        
        try:
            decimal_value = (
                self.amount
                if isinstance(self.amount, Decimal)
                else Decimal(str(self.amount))
            )
        except InvalidOperation as exc:
            raise ValueError(f"Invalid amount: {self.amount!r}.") from exc

        if not decimal_value.is_finite():
            raise ValueError("Amount must be a finite number.")

        if decimal_value <= Decimal("0"):
            raise ValueError("Amount must be greater than zero.")

        normalized_value = decimal_value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        
        object.__setattr__(self, "amount", normalized_value)

    def _validate_category(self) -> None:
        if not isinstance(self.category, str):
            raise TypeError("Category must be a string.")
        
        if not self.category.strip():
            raise ValueError("Category cannot be empty.")
        
        object.__setattr__(self, "category", self.category.strip().lower())

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "description": self.description,
            "amount": str(self.amount),
            "category": self.category,
            "expense_date": (
                self.expense_date.isoformat()
                if isinstance(self.expense_date, date)
                else self.expense_date
            ),
            "created_at": self.created_at.isoformat(),
        }
        
        
# Budget model
@dataclass(frozen=True)
class Budget:
    year: int
    month: int
    limit_amount: Decimal
    
    def __post_init__(self) -> None:
        self._validate_year()
    
    def _validate_year(self):
        if type(self.year) is not int:
            raise TypeError("Year must be an integer.")
        
        if len(str(self.year)) != 4:
            raise ValueError("Year must contain 4 values")

        object.__setattr__(self, "year", self.year)
    def _validate_month(self):
        pass
    
    def _validate_limit_amount(self):
        pass
    
budget = Budget(2000, 12, 3400)
budget.year = 1999

print(budget.year)