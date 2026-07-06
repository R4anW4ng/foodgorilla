"""
Vendor Portal API (Member 5).
Story 8: vendor register/login.
Story 5: menu item CRUD + availability toggle.
"""
from flask import Blueprint, request, jsonify
from models import vendor as vendor_model

vendor_bp = Blueprint("vendor_portal", __name__, url_prefix="/api/vendor")

# Fields a menu item form MUST include (macros are mandatory per Story 5)
REQUIRED_MEAL_FIELDS = [
    "name", "base_price", "base_calories",
    "base_protein_g", "base_carbs_g", "base_fats_g",
]


# ---------- ACCOUNT (Story 8) ----------

@vendor_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    for field in ("business_name", "email", "password"):
        if not data.get(field):
            return jsonify({"error": f"{field} is required"}), 400

    if vendor_model.get_vendor_by_email(data["email"]):
        return jsonify({"error": "Email already registered"}), 409

    vendor_id = vendor_model.create_vendor(
        data["business_name"], data["email"], data["password"]
    )
    return jsonify({"status": "ok", "vendor_id": vendor_id}), 201


@vendor_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    vendor = vendor_model.authenticate_vendor(
        data.get("email"), data.get("password")
    )
    if not vendor:
        return jsonify({"error": "Invalid credentials"}), 401

    # TODO: issue a real JWT/session token here
    return jsonify({
        "status": "ok",
        "vendor_id": vendor["vendor_id"],
        "business_name": vendor["business_name"],
    }), 200


# ---------- MENU CRUD (Story 5) ----------

@vendor_bp.route("/<int:vendor_id>/meals", methods=["POST"])
def add_meal(vendor_id):
    data = request.get_json() or {}
    missing = [f for f in REQUIRED_MEAL_FIELDS if f not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    meal_id = vendor_model.create_meal(vendor_id, data)
    return jsonify({"status": "ok", "meal_id": meal_id}), 201


@vendor_bp.route("/<int:vendor_id>/meals", methods=["GET"])
def list_meals(vendor_id):
    return jsonify({"meals": vendor_model.get_meals_by_vendor(vendor_id)}), 200


@vendor_bp.route("/<int:vendor_id>/meals/<int:meal_id>", methods=["PUT"])
def edit_meal(vendor_id, meal_id):
    data = request.get_json() or {}
    ok = vendor_model.update_meal(meal_id, vendor_id, data)
    if not ok:
        return jsonify({"error": "Meal not found or not yours"}), 404
    return jsonify({"status": "ok"}), 200


@vendor_bp.route("/<int:vendor_id>/meals/<int:meal_id>", methods=["DELETE"])
def remove_meal(vendor_id, meal_id):
    ok = vendor_model.delete_meal(meal_id, vendor_id)
    if not ok:
        return jsonify({"error": "Meal not found or not yours"}), 404
    return jsonify({"status": "ok"}), 200


@vendor_bp.route("/<int:vendor_id>/meals/<int:meal_id>/toggle", methods=["PATCH"])
def toggle_availability(vendor_id, meal_id):
    """Story 5: flip In Stock / Out of Stock."""
    data = request.get_json() or {}
    meals = vendor_model.get_meals_by_vendor(vendor_id)
    meal = next((m for m in meals if m["meal_id"] == meal_id), None)
    if not meal:
        return jsonify({"error": "Meal not found or not yours"}), 404

    new_status = data.get("is_available", not meal["is_available"])
    meal["is_available"] = new_status
    vendor_model.update_meal(meal_id, vendor_id, meal)
    return jsonify({"status": "ok", "is_available": new_status}), 200
