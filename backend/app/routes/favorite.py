from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models.favorite import Favorite
from ..models.product import Product


favorite_bp = Blueprint("favorite", __name__)


@favorite_bp.get("")
@jwt_required()
def list_favorites():
  user_id = int(get_jwt_identity())
  rows = (
    db.session.query(Favorite, Product)
    .join(Product, Product.product_id == Favorite.product_id)
    .filter(Favorite.user_id == user_id)
    .order_by(Favorite.favorite_id.desc())
    .all()
  )
  items = []
  for fav, product in rows:
    items.append(
      {
        "favorite_id": fav.favorite_id,
        "product_id": fav.product_id,
        "product_name": product.product_name,
        "origin": product.origin,
        "price": float(product.price) if product.price is not None else None,
      }
    )
  return {"items": items}


@favorite_bp.post("")
@jwt_required()
def add_favorite():
  data = request.get_json(silent=True) or {}
  user_id = int(get_jwt_identity())
  product_id = data.get("product_id")
  if not product_id:
    return {"message": "missing product_id"}, 400

  product = Product.query.get(product_id)
  if not product or product.status != 1:
    return {"message": "product not available"}, 400
  if product.user_id == user_id:
    return {"message": "cannot favorite your own product"}, 400

  existing = Favorite.query.filter_by(user_id=user_id, product_id=product_id).first()
  if existing:
    return {"favorite_id": existing.favorite_id}

  fav = Favorite(user_id=user_id, product_id=product_id)
  db.session.add(fav)
  db.session.commit()
  return {"favorite_id": fav.favorite_id}, 201


@favorite_bp.delete("/<int:favorite_id>")
@jwt_required()
def delete_favorite(favorite_id: int):
  user_id = int(get_jwt_identity())
  fav = Favorite.query.get(favorite_id)
  if not fav or fav.user_id != user_id:
    return {"message": "favorite not found"}, 404
  db.session.delete(fav)
  db.session.commit()
  return {"message": "deleted"}
