from decimal import Decimal, InvalidOperation
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity, verify_jwt_in_request
from ..extensions import db
from ..models.product import Product


product_bp = Blueprint("product", __name__)


@product_bp.get("")
def list_products():
  params = request.args.to_dict()
  keyword = (params.get("keyword") or "").strip()
  category_id = params.get("category_id")
  status_param = params.get("status")
  owner = (params.get("owner") or "").strip()

  query = Product.query

  if keyword:
    query = query.filter(Product.product_name.ilike(f"%{keyword}%"))

  if category_id:
    try:
      query = query.filter_by(category_id=int(category_id))
    except ValueError:
      return {"message": "invalid category_id"}, 400

  if status_param is None:
    query = query.filter_by(status=1)
  elif status_param != "all":
    try:
      query = query.filter_by(status=int(status_param))
    except ValueError:
      return {"message": "invalid status"}, 400

  if owner:
    if owner != "me":
      return {"message": "invalid owner"}, 400
    if "Authorization" not in request.headers:
      return {"message": "authentication required"}, 401
    try:
      verify_jwt_in_request()
    except Exception:
      return {"message": "authentication required"}, 401

    user_id = int(get_jwt_identity())
    query = query.filter_by(user_id=user_id)

  items = [product.to_dict() for product in query.order_by(Product.product_id.desc()).all()]
  return {"items": items}


@product_bp.get("/<int:product_id>")
def get_product(product_id: int):
  product = Product.query.get(product_id)
  if not product:
    return {"message": "product not found"}, 404
  return {"item": product.to_dict()}


@product_bp.post("")
@jwt_required()
def create_product():
  data = request.get_json(silent=True) or {}
  claims = get_jwt()
  role = claims.get("role")
  if role not in {"seller", "admin"}:
    return {"message": "forbidden"}, 403

  product_name = (data.get("product_name") or "").strip()
  origin = (data.get("origin") or "").strip()
  price = data.get("price")

  if not product_name or not origin or price is None:
    return {"message": "missing required fields"}, 400

  try:
    price_value = Decimal(str(price))
  except InvalidOperation:
    return {"message": "invalid price"}, 400

  product = Product(
    product_name=product_name,
    origin=origin,
    price=price_value,
    description=(data.get("description") or "").strip() or None,
    sales_period=(data.get("sales_period") or "").strip() or None,
    category_id=data.get("category_id"),
    user_id=int(get_jwt_identity()),
    status=int(data.get("status") or 1),
  )

  db.session.add(product)
  db.session.commit()
  return {"item": product.to_dict()}, 201


@product_bp.put("/<int:product_id>")
@jwt_required()
def update_product(product_id: int):
  data = request.get_json(silent=True) or {}
  claims = get_jwt()
  role = claims.get("role")

  product = Product.query.get(product_id)
  if not product:
    return {"message": "product not found"}, 404

  if role != "admin" and product.user_id != int(get_jwt_identity()):
    return {"message": "forbidden"}, 403

  if "product_name" in data:
    product.product_name = (data.get("product_name") or "").strip() or product.product_name
  if "origin" in data:
    product.origin = (data.get("origin") or "").strip() or product.origin
  if "description" in data:
    product.description = (data.get("description") or "").strip() or None
  if "sales_period" in data:
    product.sales_period = (data.get("sales_period") or "").strip() or None
  if "category_id" in data:
    product.category_id = data.get("category_id")
  if "status" in data:
    try:
      product.status = int(data.get("status"))
    except ValueError:
      return {"message": "invalid status"}, 400
  if "price" in data:
    try:
      product.price = Decimal(str(data.get("price")))
    except InvalidOperation:
      return {"message": "invalid price"}, 400

  db.session.commit()
  return {"item": product.to_dict()}


@product_bp.put("/<int:product_id>/off")
@jwt_required()
def disable_product(product_id: int):
  claims = get_jwt()
  role = claims.get("role")

  product = Product.query.get(product_id)
  if not product:
    return {"message": "product not found"}, 404

  if role != "admin" and product.user_id != int(get_jwt_identity()):
    return {"message": "forbidden"}, 403

  product.status = 0
  db.session.commit()
  return {"item": product.to_dict()}
