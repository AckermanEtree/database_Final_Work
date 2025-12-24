from flask import Blueprint, request


admin_bp = Blueprint("admin", __name__)


@admin_bp.put("/users/<int:user_id>/freeze")
def freeze_user(user_id: int):
  data = request.get_json(silent=True) or {}
  return {"message": "freeze user not implemented", "user_id": user_id, "payload": data}, 501
