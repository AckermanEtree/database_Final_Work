from datetime import datetime
from ..extensions import db


class Order(db.Model):
  __tablename__ = "Order"

  order_id = db.Column(db.Integer, primary_key=True)
  user_id = db.Column(db.Integer, db.ForeignKey("user.user_id"))
  order_time = db.Column(db.DateTime, default=datetime.utcnow)
  total_amount = db.Column(db.Numeric)
  status = db.Column(db.Integer, nullable=False, default=0)
  address = db.Column(db.String(200), nullable=False)
