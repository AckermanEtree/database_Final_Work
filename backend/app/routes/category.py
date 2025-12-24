from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt
from ..extensions import db
from ..models.category import Category


category_bp = Blueprint("category", __name__)


@category_bp.get("")
def list_categories():
  items = [
    {
      "category_id": category.category_id,
      "category_name": category.category_name,
      "description": category.description,
    }
    for category in Category.query.order_by(Category.category_id.asc()).all()
  ]
  return {"items": items}


@category_bp.post("")
@jwt_required()
def create_category():
  claims = get_jwt()
  if claims.get("role") != "admin":
    return {"message": "forbidden"}, 403

  data = request.get_json(silent=True) or {}
  name = (data.get("category_name") or "").strip()
  if not name:
    return {"message": "missing category_name"}, 400

  category = Category(
    category_name=name,
    description=(data.get("description") or "").strip() or None,
  )
  db.session.add(category)
  db.session.commit()
  return {
    "item": {
      "category_id": category.category_id,
      "category_name": category.category_name,
      "description": category.description,
    }
  }, 201
