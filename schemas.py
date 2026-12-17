from pydantic import BaseModel, Field
from typing import Literal


class Expense(BaseModel):

    description: str = Field(min_length=1)

    amount: int = Field(ge=1)

    category: Literal[
        "Food",
        "Transportation",
        "Shopping",
        "Rent",
        "Education",
        "Healthcare",
        "Entertainment",
        "Others"
    ]


class ExpenseList(BaseModel):

    expenses: list[Expense]