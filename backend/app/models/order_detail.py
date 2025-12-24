from ..extensions import db


class OrderDetail(db.Model):
  __tablename__ = "OrderDetail"

  detail_id = db.Column(db.Integer, primary_key=True)
  order_id = db.Column(db.Integer, db.ForeignKey("Order.order_id"))
  product_id = db.Column(db.Integer, db.ForeignKey("Product.product_id"))
  quantity = db.Column(db.Integer, nullable=False)
  unit_price = db.Column(db.Numeric, nullable=False)
