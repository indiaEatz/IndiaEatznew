from sqlalchemy.exc import IntegrityError
from models import db
from apps.reviews import review_dao as dao


# 1. VALIDATE REVIEW
def validate_review(data):
    rating = data.get("rating")
    comment = data.get("comment")

    if type(rating) is not int or not 1 <= rating <= 5:
        return "Rating must be an integer between 1 and 5"

    if not isinstance(comment, str) or not comment.strip():
        return "Comment is required"

    if len(comment) > 2000:
        return "Comment must not exceed 2000 characters"

    return None


# 2. CREATE REVIEW
def create_review(user_id, data):
    error = validate_review(data)
    if error:
        return {"message": error}, 400

    product_id = data.get("product_id")

    if type(product_id) is not int or product_id < 1:
        return {"message": "Valid product_id is required"}, 400

    if not dao.get_product(product_id):
        return {"message": "Product not found"}, 404

    # NEW: CHECK VERIFIED PURCHASE
    if not dao.has_verified_purchase(user_id, product_id):
        return {
            "message": "You can review only products from delivered orders"
        }, 403

    try:
        review_id = dao.add_review(
            user_id,
            product_id,
            data["rating"],
            data["comment"].strip()
        )

        return {
            "message": "Review created",
            "id": review_id
        }, 201

    except IntegrityError:
        db.session.rollback()
        return {"message": "Review already exists or invalid data"}, 409


# 3. CHECK REVIEW OWNERSHIP
def owned_review(review_id, user_id):
    review = dao.get_review(review_id)

    if not review:
        return None, ({"message": "Review not found"}, 404)

    if str(review["user_id"]) != str(user_id):
        return None, ({"message": "Not your review"}, 403)

    return review, None


# 4. EDIT REVIEW
def edit_review(review_id, user_id, data):
    review, error = owned_review(review_id, user_id)

    if error:
        return error

    error = validate_review(data)
    if error:
        return {"message": error}, 400

    dao.update_review(
        review_id,
        user_id,
        data["rating"],
        data["comment"].strip()
    )

    return {"message": "Review updated"}, 200


# 5. DELETE REVIEW
def remove_review(review_id, user_id):
    review, error = owned_review(review_id, user_id)

    if error:
        return error

    dao.delete_review(review_id, user_id)

    return {"message": "Review deleted"}, 200


# 6. REPORT REVIEW
def report_review(review_id, user_id, data):
    review = dao.get_review(review_id)

    if not review:
        return {"message": "Review not found"}, 404

    if str(review["user_id"]) == str(user_id):
        return {"message": "Cannot report your own review"}, 400

    reason = data.get("reason")

    if not isinstance(reason, str) or not reason.strip():
        return {"message": "Reason is required"}, 400

    if len(reason.strip()) > 255:
        return {"message": "Reason is too long"}, 400

    try:
        report_id = dao.add_report(
            review_id,
            user_id,
            reason.strip()
        )

        return {
            "message": "Report submitted",
            "id": report_id
        }, 201

    except IntegrityError:
        db.session.rollback()
        return {
            "message": "Already reported or review unavailable"
        }, 409