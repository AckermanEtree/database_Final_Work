from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from ..extensions import db
from ..models.complaint import Complaint
from ..models.order import Order


complaint_bp = Blueprint("complaint", __name__)


@complaint_bp.post("")
@jwt_required()
def create_complaint():
  data = request.get_json(silent=True) or {}
  user_id = int(get_jwt_identity())
  order_id = data.get("order_id")
  complaint_type = (data.get("type") or "").strip()
  reason = (data.get("reason") or "").strip()

  if not order_id or not complaint_type:
    return {"message": "missing required fields"}, 400

  order = Order.query.get(order_id)
  if not order or order.user_id != user_id:
    return {"message": "order not found"}, 404

  complaint = Complaint(
    order_id=order_id,
    user_id=user_id,
    type=complaint_type,
    reason=reason or None,
    status=0,
  )
  db.session.add(complaint)
  db.session.commit()
  return {"complaint_id": complaint.complaint_id}, 201


@complaint_bp.get("")
@jwt_required()
def list_complaints():
  params = request.args.to_dict()
  claims = get_jwt()
  role = claims.get("role")
  user_id = int(get_jwt_identity())

  query = Complaint.query
  if role != "admin":
    query = query.filter_by(user_id=user_id)

  items = []
  for complaint in query.order_by(Complaint.complaint_id.desc()).all():
    items.append(
      {
        "complaint_id": complaint.complaint_id,
        "order_id": complaint.order_id,
        "user_id": complaint.user_id,
        "type": complaint.type,
        "reason": complaint.reason,
        "solution": complaint.solution,
        "status": complaint.status,
        "create_time": complaint.create_time.isoformat() if complaint.create_time else None,
      }
    )

  return {"items": items, "params": params}


@complaint_bp.put("/<int:complaint_id>/handle")
@jwt_required()
def handle_complaint(complaint_id: int):
  data = request.get_json(silent=True) or {}
  claims = get_jwt()
  if claims.get("role") != "admin":
    return {"message": "forbidden"}, 403

  complaint = Complaint.query.get(complaint_id)
  if not complaint:
    return {"message": "complaint not found"}, 404

  solution = (data.get("solution") or "").strip()
  status = data.get("status")
  if status is None:
    return {"message": "missing status"}, 400

  try:
    status_value = int(status)
  except (TypeError, ValueError):
    return {"message": "invalid status"}, 400

  complaint.solution = solution or None
  complaint.status = status_value
  db.session.commit()
  return {"complaint_id": complaint.complaint_id, "status": complaint.status}
