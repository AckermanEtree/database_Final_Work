from datetime import datetime
from ..extensions import db


class Product(db.Model):
  __tablename__ = "Product"

  product_id = db.Column(db.Integer, primary_key=True)
  category_id = db.Column(db.Integer, db.ForeignKey("Category.category_id"))
  user_id = db.Column(db.Integer, db.ForeignKey("user.user_id"))
  product_name = db.Column(db.String(100), nullable=False)
  description = db.Column(db.Text)
  origin = db.Column(db.String(100), nullable=False)
  price = db.Column(db.Numeric)
  sales_period = db.Column(db.String(50))
  status = db.Column(db.Integer, nullable=False, default=1)
  create_time = db.Column(db.DateTime, default=datetime.utcnow)

  def to_dict(self):
    return {
      "product_id": self.product_id,
      "category_id": self.category_id,
      "user_id": self.user_id,
      "product_name": self.product_name,
      "description": self.description,
      "origin": self.origin,
      "price": float(self.price) if self.price is not None else None,
      "sales_period": self.sales_period,
      "status": self.status,
      "create_time": self.create_time.isoformat() if self.create_time else None,
    }
