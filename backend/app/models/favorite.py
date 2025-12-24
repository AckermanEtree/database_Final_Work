from datetime import datetime
from ..extensions import db


class Favorite(db.Model):
  __tablename__ = "Favorite"

  favorite_id = db.Column(db.Integer, primary_key=True)
  product_id = db.Column(db.Integer, db.ForeignKey("Product.product_id"))
  user_id = db.Column(db.Integer, db.ForeignKey("user.user_id"))
  fav_time = db.Column(db.DateTime, default=datetime.utcnow)
