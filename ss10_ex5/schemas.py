from pydantic import BaseModel


class MembershipCreate(BaseModel):
    card_number: str
    customer_id: int