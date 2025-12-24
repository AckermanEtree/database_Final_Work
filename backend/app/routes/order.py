from decimal import Decimal, InvalidOperation
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from ..extensions import db
from ..models.order import Order
from ..models.order_detail import OrderDetail
from ..models.cart import Cart
from ..models.product import Product


order_bp = Blueprint("order", __name__)


@order_bp.post("")
@jwt_required()
def create_order():
  data = request.get_json(silent=True) or {}
  user_id = int(get_jwt_identity())
  address = (data.get("address") or "").strip()
  from_cart = bool(data.get("from_cart"))
  items = data.get("items") or []

  if not address:
    return {"message": "missing address"}, 400
  if not from_cart and (not isinstance(items, list) or not items):
    return {"message": "missing items"}, 400

  total_amount = Decimal("0")
  order_items = []

  if from_cart:
    cart_rows = Cart.query.filter_by(user_id=user_id).all()
    if not cart_rows:
      return {"message": "cart is empty"}, 400
    for cart in cart_rows:
      product = Product.query.get(cart.product_id)
      if not product or product.status != 1:
        return {"message": f"product {cart.product_id} not available"}, 400
      if product.user_id == user_id:
        return {"message": "cannot buy your own product"}, 400
      if product.price is None:
        return {"message": f"product {cart.product_id} price missing"}, 400
      quantity_value = int(cart.quantity)
      if quantity_value <= 0:
        return {"message": "invalid quantity"}, 400
      unit_price_value = Decimal(str(product.price))
      total_amount += unit_price_value * quantity_value
      order_items.append((product.product_id, quantity_value, unit_price_value))
  else:
    for item in items:
      product_id = item.get("product_id")
      quantity = item.get("quantity")
      unit_price = item.get("unit_price")
      if not product_id or not quantity or unit_price is None:
        return {"message": "invalid item"}, 400

      product = Product.query.get(product_id)
      if not product or product.status != 1:
        return {"message": f"product {product_id} not available"}, 400
      if product.user_id == user_id:
        return {"message": "cannot buy your own product"}, 400

      try:
        quantity_value = int(quantity)
        unit_price_value = Decimal(str(unit_price))
      except (ValueError, InvalidOperation):
        return {"message": "invalid quantity or price"}, 400

      if quantity_value <= 0:
        return {"message": "invalid quantity"}, 400

      total_amount += unit_price_value * quantity_value
      order_items.append((product_id, quantity_value, unit_price_value))

  order = Order(
    user_id=user_id,
    address=address,
    total_amount=total_amount,
    status=0,
  )
  db.session.add(order)
  db.session.flush()

  for product_id, quantity_value, unit_price_value in order_items:
    detail = OrderDetail(
      order_id=order.order_id,
      product_id=product_id,
      quantity=quantity_value,
      unit_price=unit_price_value,
    )
    db.session.add(detail)

  if from_cart:
    Cart.query.filter_by(user_id=user_id).delete()

  db.session.commit()
  return {"order_id": order.order_id}, 201


@order_bp.get("")
@jwt_required()
def list_orders():
  claims = get_jwt()
  role = claims.get("role")
  user_id = int(get_jwt_identity())

  if role == "seller":
    rows = (
      db.session.query(Order, OrderDetail, Product)
      .join(OrderDetail, OrderDetail.order_id == Order.order_id)
      .join(Product, Product.product_id == OrderDetail.product_id)
      .filter(Product.user_id == user_id)
      .order_by(Order.order_id.desc())
      .all()
    )
    order_map = {}
    for order, detail, product in rows:
      entry = order_map.setdefault(
        order.order_id,
        {
          "order_id": order.order_id,
          "user_id": order.user_id,
          "order_time": order.order_time.isoformat() if order.order_time else None,
          "total_amount": float(order.total_amount) if order.total_amount is not None else None,
          "status": order.status,
          "address": order.address,
          "details": [],
        },
      )
      entry["details"].append(
        {
          "detail_id": detail.detail_id,
          "product_id": detail.product_id,
          "product_name": product.product_name,
          "quantity": detail.quantity,
          "unit_price": float(detail.unit_price) if detail.unit_price is not None else None,
        }
      )
    items = list(order_map.values())
  else:
    orders = Order.query.filter_by(user_id=user_id).order_by(Order.order_id.desc()).all()
    items = []
    for order in orders:
      details = (
        db.session.query(OrderDetail, Product)
        .join(Product, Product.product_id == OrderDetail.product_id)
        .filter(OrderDetail.order_id == order.order_id)
        .all()
      )
      detail_items = [
        {
          "detail_id": detail.detail_id,
          "product_id": detail.product_id,
          "product_name": product.product_name,
          "quantity": detail.quantity,
          "unit_price": float(detail.unit_price) if detail.unit_price is not None else None,
        }
        for detail, product in details
      ]
      items.append(
        {
          "order_id": order.order_id,
          "user_id": order.user_id,
          "order_time": order.order_time.isoformat() if order.order_time else None,
          "total_amount": float(order.total_amount) if order.total_amount is not None else None,
          "status": order.status,
          "address": order.address,
          "details": detail_items,
        }
      )

  return {"items": items}


@order_bp.get("/<int:order_id>")
def get_order(order_id: int):
  return {"message": "get order not implemented", "order_id": order_id}, 501


@order_bp.put("/<int:order_id>/status")
@jwt_required()
def update_order_status(order_id: int):
  data = request.get_json(silent=True) or {}
  new_status = data.get("status")
  if new_status is None:
    return {"message": "missing status"}, 400

  try:
    new_status = int(new_status)
  except (TypeError, ValueError):
    return {"message": "invalid status"}, 400

  order = Order.query.get(order_id)
  if not order:
    return {"message": "order not found"}, 404

  claims = get_jwt()
  role = claims.get("role")
  user_id = int(get_jwt_identity())

  if role == "buyer":
    if order.user_id != user_id:
      return {"message": "forbidden"}, 403
    if (order.status, new_status) not in {(0, 1), (2, 3)}:
      return {"message": "invalid transition"}, 400
  elif role == "seller":
    owns = (
      db.session.query(OrderDetail)
      .join(Product, Product.product_id == OrderDetail.product_id)
      .filter(OrderDetail.order_id == order_id, Product.user_id == user_id)
      .first()
    )
    if not owns:
      return {"message": "forbidden"}, 403
    if (order.status, new_status) != (1, 2):
      return {"message": "invalid transition"}, 400
  elif role == "admin":
    pass
  else:
    return {"message": "forbidden"}, 403

  order.status = new_status
  db.session.commit()
  return {"order_id": order.order_id, "status": order.status}
