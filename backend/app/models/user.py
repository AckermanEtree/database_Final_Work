from datetime import datetime
from ..extensions import db


class User(db.Model):
  __tablename__ = "user"

  user_id = db.Column(db.Integer, primary_key=True)
  username = db.Column(db.String(50), nullable=False)
  password = db.Column(db.String(255), nullable=False)
  real_name = db.Column(db.String(20))
  phone = db.Column(db.String(20), nullable=False)
  role = db.Column(db.String(20), nullable=False)
  status = db.Column(db.Integer, nullable=False, default=1)
  violation_count = db.Column(db.Integer, default=0)
  create_time = db.Column(db.DateTime, default=datetime.utcnow)

  def to_dict(self):
    return {
      "user_id": self.user_id,
      "username": self.username,
      "real_name": self.real_name,
      "phone": self.phone,
      "role": self.role,
      "status": self.status,
      "violation_count": self.violation_count,
      "create_time": self.create_time.isoformat() if self.create_time else None,
    }
