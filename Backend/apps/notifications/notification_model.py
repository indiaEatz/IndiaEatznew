from datetime import datetime
from models import db


class Notification(db.Model):

    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)

    seller_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    title = db.Column(db.String(150), nullable=False)

    message = db.Column(db.Text, nullable=False)

    type = db.Column(db.String(50), nullable=False)

    reference_id = db.Column(db.Integer, nullable=True)

    reference_type = db.Column(db.String(30), nullable=True)

    is_read = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


class NotificationSettings(db.Model):

    __tablename__ = "notification_settings"

    id = db.Column(db.Integer, primary_key=True)

    seller_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        unique=True
    )

    email_notifications = db.Column(
        db.Boolean,
        default=True
    )

    order_alerts = db.Column(
        db.Boolean,
        default=True
    )

    payment_alerts = db.Column(
        db.Boolean,
        default=True
    )

    food_updates = db.Column(
        db.Boolean,
        default=True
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