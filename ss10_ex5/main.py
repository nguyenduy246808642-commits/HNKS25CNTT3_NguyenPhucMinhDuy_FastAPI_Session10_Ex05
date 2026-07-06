from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import CustomerModel, MembershipModel
from schemas import MembershipCreate

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/memberships", status_code=status.HTTP_201_CREATED)
def create_membership(
    membership: MembershipCreate,
    db: Session = Depends(get_db)
):
    customer = (
        db.query(CustomerModel)
        .filter(CustomerModel.id == membership.customer_id)
        .first()
    )

    if customer is None:
        raise HTTPException(
            status_code=400,
            detail="Khách hàng không tồn tại"
        )

    new_membership = MembershipModel(
        card_number=membership.card_number,
        customer_id=membership.customer_id
    )

    db.add(new_membership)
    db.commit()
    db.refresh(new_membership)

    return {
        "message": "Tạo thẻ thành viên thành công",
        "data": new_membership
    }