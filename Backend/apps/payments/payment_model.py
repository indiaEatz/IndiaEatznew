
from datetime import datetime
from models import db


class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.Integer, primary_key=True)

    # Existing Order ID
    order_id = db.Column(
        db.Integer,
        nullable=False,
        index=True
    )

    # Existing Customer ID
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    razorpay_order_id = db.Column(
        db.String(100),
        unique=True,
        nullable=True
    )

    razorpay_payment_id = db.Column(
        db.String(100),
        unique=True,
        nullable=True
    )

    amount = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    currency = db.Column(
        db.String(10),
        default="INR"
    )

    payment_method = db.Column(
        db.String(50),
        nullable=True
    )

    payment_status = db.Column(
        db.String(30),
        default="Pending"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def to_dict(self):
        return {
            "id": self.id,
            "order_id": self.order_id,
            "user_id": self.user_id,
            "razorpay_order_id": self.razorpay_order_id,
            "razorpay_payment_id": self.razorpay_payment_id,
            "amount": float(self.amount),
            "currency": self.currency,
            "payment_method": self.payment_method,
            "payment_status": self.payment_status,
            "created_at": (
                self.created_at.isoformat()
                if self.created_at else None
            )
        }
