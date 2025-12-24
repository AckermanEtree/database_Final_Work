from datetime import datetime
from ..extensions import db


class Complaint(db.Model):
  __tablename__ = "Complaint"

  complaint_id = db.Column(db.Integer, primary_key=True)
  order_id = db.Column(db.Integer, db.ForeignKey("Order.order_id"))
  user_id = db.Column(db.Integer, db.ForeignKey("user.user_id"))
  type = db.Column(db.String(50), nullable=False)
  reason = db.Column(db.String(255))
  solution = db.Column(db.String(255))
  status = db.Column(db.Integer, nullable=False, default=0)
  create_time = db.Column(db.DateTime, default=datetime.utcnow)
