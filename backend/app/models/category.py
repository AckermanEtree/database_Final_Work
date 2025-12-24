from ..extensions import db


class Category(db.Model):
  __tablename__ = "Category"

  category_id = db.Column(db.Integer, primary_key=True)
  category_name = db.Column(db.String(50), nullable=False)
  description = db.Column(db.Text)
