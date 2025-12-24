from datetime import datetime
from ..extensions import db


class Cart(db.Model):
  __tablename__ = "Cart"

  cart_id = db.Column(db.Integer, primary_key=True)
  product_id = db.Column(db.Integer, db.ForeignKey("Product.product_id"))
  user_id = db.Column(db.Integer, db.ForeignKey("user.user_id"))
  quantity = db.Column(db.Integer, nullable=False)
  add_time = db.Column(db.DateTime, default=datetime.utcnow)
