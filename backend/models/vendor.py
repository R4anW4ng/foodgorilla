"""
Vendor data-access layer (Member 5).
Handles the Vendors table + Meals owned by a vendor.
NOTE: db.get_connection() is the shared connection helper your
team will wire up in models/db.py.
"""
from models.db import get_connection
from utils.auth import hash_password, verify_password


# ---------- VENDOR ACCOUNT (Story 8) ----------

def create_vendor(business_name, email, password):
    """Register a new vendor with a securely hashed password."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO Vendors (business_name, email, password_hash) "
        "VALUES (%s, %s, %s)",
        (business_name, email, hash_password(password)),
    )
    conn.commit()
    vendor_id = cur.lastrowid
    cur.close()
    conn.close()
    return vendor_id


def get_vendor_by_email(email):
    """Fetch a vendor row by email (used during login)."""
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Vendors WHERE email = %s", (email,))
    vendor = cur.fetchone()
    cur.close()
    conn.close()
    return vendor


def authenticate_vendor(email, password):
    """Return the vendor dict if credentials are valid, else None."""
    vendor = get_vendor_by_email(email)
    if vendor and verify_password(password, vendor["password_hash"]):
        return vendor
    return None


# ---------- MENU ITEM CRUD (Story 5) ----------

def create_meal(vendor_id, data):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO Meals "
        "(vendor_id, name, base_price, base_calories, base_protein_g, "
        " base_carbs_g, base_fats_g, is_available) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
        (vendor_id, data["name"], data["base_price"], data["base_calories"],
         data["base_protein_g"], data["base_carbs_g"], data["base_fats_g"],
         data.get("is_available", True)),
    )
    conn.commit()
    meal_id = cur.lastrowid
    cur.close()
    conn.close()
    return meal_id


def get_meals_by_vendor(vendor_id):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Meals WHERE vendor_id = %s", (vendor_id,))
    meals = cur.fetchall()
    cur.close()
    conn.close()
    return meals


def update_meal(meal_id, vendor_id, data):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE Meals SET name=%s, base_price=%s, base_calories=%s, "
        "base_protein_g=%s, base_carbs_g=%s, base_fats_g=%s, is_available=%s "
        "WHERE meal_id=%s AND vendor_id=%s",  # vendor_id guard = can't edit others' meals
        (data["name"], data["base_price"], data["base_calories"],
         data["base_protein_g"], data["base_carbs_g"], data["base_fats_g"],
         data.get("is_available", True), meal_id, vendor_id),
    )
    conn.commit()
    rows = cur.rowcount
    cur.close()
    conn.close()
    return rows > 0


def delete_meal(meal_id, vendor_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM Meals WHERE meal_id=%s AND vendor_id=%s",
        (meal_id, vendor_id),
    )
    conn.commit()
    rows = cur.rowcount
    cur.close()
    conn.close()
    return rows > 0
