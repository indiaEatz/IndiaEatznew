
from models import db
from apps.notifications.notification_model import (
    Notification,
    NotificationSettings
)


# 1. CREATE NOTIFICATION
def create_notification(
    seller_id,
    title,
    message,
    notification_type,
    reference_id=None,
    reference_type=None
):
    try:
        notification = Notification(
            seller_id=seller_id,
            title=title,
            message=message,
            type=notification_type,
            reference_id=reference_id,
            reference_type=reference_type
        )

        db.session.add(notification)
        db.session.commit()

        return notification

    except Exception:
        db.session.rollback()
        raise


# 2. GET SELLER NOTIFICATIONS
def get_notifications(seller_id, page=1, per_page=20):

    return Notification.query.filter_by(
        seller_id=seller_id
    ).order_by(
        Notification.created_at.desc()
    ).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )


# 3. GET UNREAD NOTIFICATIONS
def get_unread_notifications(seller_id):

    return Notification.query.filter_by(
        seller_id=seller_id,
        is_read=False
    ).order_by(
        Notification.created_at.desc()
    ).all()


# 4. GET UNREAD COUNT
def get_unread_count(seller_id):

    return Notification.query.filter_by(
        seller_id=seller_id,
        is_read=False
    ).count()


# 5. MARK NOTIFICATION AS READ
def mark_as_read(notification_id, seller_id):

    notification = Notification.query.filter_by(
        id=notification_id,
        seller_id=seller_id
    ).first()

    if not notification:
        return None

    notification.is_read = True
    db.session.commit()

    return notification


# 6. MARK ALL NOTIFICATIONS AS READ
def mark_all_as_read(seller_id):

    Notification.query.filter_by(
        seller_id=seller_id,
        is_read=False
    ).update(
        {"is_read": True}
    )

    db.session.commit()


# 7. DELETE NOTIFICATION
def delete_notification(notification_id, seller_id):

    notification = Notification.query.filter_by(
        id=notification_id,
        seller_id=seller_id
    ).first()

    if not notification:
        return False

    db.session.delete(notification)
    db.session.commit()

    return True


# 8. CLEAR ALL NOTIFICATIONS
def clear_all_notifications(seller_id):

    Notification.query.filter_by(
        seller_id=seller_id
    ).delete()

    db.session.commit()


# 9. GET SELLER SETTINGS
def get_notification_settings(seller_id):

    settings = NotificationSettings.query.filter_by(
        seller_id=seller_id
    ).first()

    if not settings:
        settings = NotificationSettings(seller_id=seller_id)
        db.session.add(settings)
        db.session.commit()

    return settings


# 10. UPDATE SELLER SETTINGS
def update_notification_settings(seller_id, data):

    settings = get_notification_settings(seller_id)

    allowed_fields = [
        "email_notifications",
        "order_alerts",
        "payment_alerts",
        "food_updates"
    ]

    for field in allowed_fields:
        if field in data:
            value = data[field]

            if not isinstance(value, bool):
                raise ValueError(
                    f"{field} must be true or false"
                )

            setattr(settings, field, value)

    db.session.commit()

    return settings
