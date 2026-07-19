from pydantic import BaseModel, Field


class CheckoutIn(BaseModel):
    """Dummy checkout payload -- no real payment gateway is integrated.
    Fields are validated for shape only, for the prototype's form feel, and
    are never persisted anywhere."""

    cardholder_name: str = Field(min_length=1, max_length=255)
    card_number: str = Field(min_length=12, max_length=19)
    expiry: str = Field(min_length=4, max_length=7)
    cvc: str = Field(min_length=3, max_length=4)
