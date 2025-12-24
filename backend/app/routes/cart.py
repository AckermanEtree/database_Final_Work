from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models.cart import Cart
from ..models.product import Product


cart_bp = Blueprint("cart", __name__)


@cart_bp.get("")
@jwt_required()
def list_cart():
  user_id = int(get_jwt_identity())
  rows = (
    db.session.query(Cart, Product)
    .join(Product, Product.product_id == Cart.product_id)
    .filter(Cart.user_id == user_id)
    .order_by(Cart.cart_id.desc())
    .all()
  )
  items = []
  for cart, product in rows:
    items.append(
      {
        "cart_id": cart.cart_id,
        "product_id": cart.product_id,
        "product_name": product.product_name,
        "origin": product.origin,
        "price": float(product.price) if product.price is not None else None,
        "quantity": cart.quantity,
      }
    )
  return {"items": items}


@cart_bp.post("")
@jwt_required()
def add_cart_item():
  data = request.get_json(silent=True) or {}
  user_id = int(get_jwt_identity())
  product_id = data.get("product_id")
  quantity = data.get("quantity", 1)

  if not product_id:
    return {"message": "missing product_id"}, 400

  product = Product.query.get(product_id)
  if not product or product.status != 1:
    return {"message": "product not available"}, 400
  if product.user_id == user_id:
    return {"message": "cannot add your own product"}, 400

  try:
    quantity_value = int(quantity)
  except (TypeError, ValueError):
    return {"message": "invalid quantity"}, 400

  if quantity_value <= 0:
    return {"message": "invalid quantity"}, 400

  existing = Cart.query.filter_by(user_id=user_id, product_id=product_id).first()
  if existing:
    existing.quantity += quantity_value
    db.session.commit()
    return {"cart_id": existing.cart_id, "quantity": existing.quantity}

  cart = Cart(user_id=user_id, product_id=product_id, quantity=quantity_value)
  db.session.add(cart)
  db.session.commit()
  return {"cart_id": cart.cart_id, "quantity": cart.quantity}, 201


@cart_bp.put("/<int:cart_id>")
@jwt_required()
def update_cart_item(cart_id: int):
  data = request.get_json(silent=True) or {}
  user_id = int(get_jwt_identity())
  quantity = data.get("quantity")
  if quantity is None:
    return {"message": "missing quantity"}, 400

  try:
    quantity_value = int(quantity)
  except (TypeError, ValueError):
    return {"message": "invalid quantity"}, 400

  if quantity_value <= 0:
    return {"message": "invalid quantity"}, 400

  cart = Cart.query.get(cart_id)
  if not cart or cart.user_id != user_id:
    return {"message": "cart item not found"}, 404

  cart.quantity = quantity_value
  db.session.commit()
  return {"cart_id": cart.cart_id, "quantity": cart.quantity}


@cart_bp.delete("/<int:cart_id>")
@jwt_required()
def delete_cart_item(cart_id: int):
  user_id = int(get_jwt_identity())
  cart = Cart.query.get(cart_id)
  if not cart or cart.user_id != user_id:
    return {"message": "cart item not found"}, 404
  db.session.delete(cart)
  db.session.commit()
  return {"message": "deleted"}
