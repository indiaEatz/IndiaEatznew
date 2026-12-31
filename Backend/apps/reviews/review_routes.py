from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    jwt_required, get_jwt_identity, get_jwt
)
from models import db, User
from apps.reviews import review_services as service
from apps.reviews import review_dao as dao

review_bp = Blueprint(
    "reviews", __name__, url_prefix="/api/reviews"
)


def respond(result):
    body, status = result
    return jsonify(body), status


def current_user_id():
    return int(get_jwt_identity())


def is_admin():
    user = db.session.get(User, current_user_id())
    return user is not None and user.role == "admin"


@review_bp.route("/", methods=["POST"])
@jwt_required()
def create_review():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"message": "JSON object required"}), 400
    return respond(service.create_review(current_user_id(), data))


@review_bp.route("/product/<int:product_id>", methods=["GET"])
def get_product_reviews(product_id):
    if not dao.get_product(product_id):
        return jsonify({"message": "Product not found"}), 404

    reviews = dao.product_reviews(product_id)
    average = (
        sum(r["rating"] for r in reviews) / len(reviews)
        if reviews else 0
    )
    return jsonify({
        "reviews": reviews,
        "average_rating": round(average, 2),
        "count": len(reviews)
    }), 200


@review_bp.route("/my-reviews", methods=["GET"])
@jwt_required()
def get_my_reviews():
    return jsonify(dao.my_reviews(current_user_id())), 200


@review_bp.route("/<int:review_id>", methods=["PUT"])
@jwt_required()
def update_review(review_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"message": "JSON object required"}), 400
    return respond(service.edit_review(
        review_id, current_user_id(), data
    ))


@review_bp.route("/<int:review_id>", methods=["DELETE"])
@jwt_required()
def delete_review(review_id):
    return respond(service.remove_review(review_id, current_user_id()))


@review_bp.route("/<int:review_id>/report", methods=["POST"])
@jwt_required()
def report_review(review_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"message": "JSON object required"}), 400
    return respond(service.report_review(review_id, current_user_id(), data))


@review_bp.route("/reports", methods=["GET"])
@jwt_required()
def get_reports():
    if not is_admin():
        return jsonify({"message": "Admin access required"}), 403
    return jsonify(dao.get_reports()), 200


@review_bp.route("/reports/<int:report_id>", methods=["PATCH"])
@jwt_required()
def update_report(report_id):
    if not is_admin():
        return jsonify({"message": "Admin access required"}), 403

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or data.get("status") not in (
        "resolved", "dismissed"
    ):
        return jsonify({"message": "Invalid status"}), 400

    if not dao.update_report(report_id, data["status"]):
        return jsonify({"message": "Report not found"}), 404

    return jsonify({"message": "Report updated"}), 200