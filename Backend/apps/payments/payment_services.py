
import os
import razorpay

from decimal import Decimal
from dotenv import load_dotenv
from sqlalchemy import text

from models import db
from apps.payments.payment_model import Payment

load_dotenv()


# RAZORPAY CLIENT
def get_razorpay_client():

    key_id = os.getenv("RAZORPAY_KEY_ID")
    key_secret = os.getenv("RAZORPAY_KEY_SECRET")

    if not key_id or not key_secret:
        raise ValueError("Razorpay credentials are missing")

    return razorpay.Client(
        auth=(key_id, key_secret)
    )


# GET EXISTING ORDER
def get_order(order_id):

    result = db.session.execute(
        text("""
            SELECT id, user_id, total_amount,
                   payment_method, payment_status
            FROM orders
            WHERE id = :order_id
        """),
        {"order_id": order_id}
    ).mappings().first()

    return result


# CREATE PAYMENT ORDER
def create_payment_order(order_id, user_id):

    order = get_order(order_id)

    if not order:
        raise ValueError("Order not found")

    if order["user_id"] != user_id:
        raise ValueError("Unauthorized order access")

    if order["payment_status"] != "Pending":
        raise ValueError("Order is not available for payment")

    amount = Decimal(str(order["total_amount"]))

    if amount <= 0:
        raise ValueError("Invalid payment amount")

    amount_in_paise = int(amount * 100)

    client = get_razorpay_client()

    razorpay_order = client.order.create({
        "amount": amount_in_paise,
        "currency": "INR",
        "receipt": f"order_{order_id}",
        "notes": {
            "order_id": str(order_id),
            "user_id": str(user_id)
        }
    })

    payment = Payment(
        order_id=order_id,
        user_id=user_id,
        razorpay_order_id=razorpay_order["id"],
        amount=amount,
        currency="INR",
        payment_method="Razorpay",
        payment_status="Pending"
    )

    try:
        db.session.add(payment)
        db.session.commit()

    except Exception:
        db.session.rollback()
        raise

    return {
        "payment_id": payment.id,
        "razorpay_order_id": razorpay_order["id"],
        "amount": amount_in_paise,
        "currency": "INR",
        "key_id": os.getenv("RAZORPAY_KEY_ID")
    }


# VERIFY PAYMENT
def verify_payment(
    razorpay_order_id,
    razorpay_payment_id,
    razorpay_signature,
    user_id
):

    client = get_razorpay_client()

    payment = Payment.query.filter_by(
        razorpay_order_id=razorpay_order_id,
        user_id=user_id
    ).first()

    if not payment:
        raise ValueError("Payment not found")

    if payment.payment_status == "Success":
        if payment.razorpay_payment_id == razorpay_payment_id:
            return payment.to_dict()

        raise ValueError("Payment already completed")

    if payment.payment_status != "Pending":
        raise ValueError("Payment is not pending")

    # Verify Razorpay signature
    client.utility.verify_payment_signature({
        "razorpay_order_id": razorpay_order_id,
        "razorpay_payment_id": razorpay_payment_id,
        "razorpay_signature": razorpay_signature
    })

    # Confirm payment details with Razorpay
    razorpay_payment = client.payment.fetch(
        razorpay_payment_id
    )

    if razorpay_payment.get("order_id") != razorpay_order_id:
        raise ValueError("Payment order mismatch")

    if razorpay_payment.get("status") != "captured":
        raise ValueError("Payment has not been captured")

    if int(razorpay_payment.get("amount", 0)) != int(payment.amount * 100):
        raise ValueError("Payment amount mismatch")

    try:
        order = get_order(payment.order_id)

        if not order or order["user_id"] != user_id:
            raise ValueError("Order not found")

        payment.razorpay_payment_id = razorpay_payment_id
        payment.payment_status = "Success"

        db.session.execute(
            text("""
                UPDATE orders
                SET payment_status = 'Paid',
                    payment_method = 'Razorpay'
                WHERE id = :order_id
                  AND user_id = :user_id
            """),
            {
                "order_id": payment.order_id,
                "user_id": user_id
            }
        )

        db.session.commit()

        return payment.to_dict()

    except Exception:
        db.session.rollback()
        raise
