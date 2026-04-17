from decimal import Decimal

from pydantic import BaseModel, EmailStr, Field


class QuoteItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class QuoteItemRead(BaseModel):
    id: int
    product_id: int
    product_name: str
    quantity: int
    unit_price: Decimal
    subtotal: Decimal

    model_config = {"from_attributes": True}


class QuoteBase(BaseModel):
    customer_name: str = Field(min_length=3, max_length=255)
    customer_email: EmailStr
    notes: str | None = None
    status: str = Field(default="draft", pattern="^(draft|sent|approved|rejected)$")


class QuoteCreate(QuoteBase):
    items: list[QuoteItemCreate] = Field(min_length=1)


class QuoteUpdate(QuoteBase):
    items: list[QuoteItemCreate] = Field(min_length=1)


class QuoteRead(QuoteBase):
    id: int
    folio: str
    total: Decimal
    items: list[QuoteItemRead]

    model_config = {"from_attributes": True}
