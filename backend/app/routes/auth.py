from flask import Blueprint, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from ..extensions import db
from ..models.user import User
from ..utils.security import hash_password, verify_password


auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/register")
def register():
  data = request.get_json(silent=True) or {}
  username = (data.get("username") or "").strip()
  password = data.get("password") or ""
  phone = (data.get("phone") or "").strip()
  role = (data.get("role") or "buyer").strip()

  if not username or not password or not phone:
    return {"message": "missing required fields"}, 400

  if role not in {"buyer", "seller", "admin"}:
    return {"message": "invalid role"}, 400

  existing = User.query.filter_by(username=username).first()
  if existing:
    return {"message": "username already exists"}, 409

  user = User(
    username=username,
    password=hash_password(password),
    phone=phone,
    role=role,
    status=1,
  )
  db.session.add(user)
  db.session.commit()

  token = create_access_token(identity=str(user.user_id), additional_claims={"role": user.role})
  return {"access_token": token, "user": user.to_dict()}, 201


@auth_bp.post("/login")
def login():
  data = request.get_json(silent=True) or {}
  username = (data.get("username") or "").strip()
  password = data.get("password") or ""

  if not username or not password:
    return {"message": "missing credentials"}, 400

  user = User.query.filter_by(username=username).first()
  if not user:
    return {"message": "invalid credentials"}, 401

  if user.status == 0:
    return {"message": "account frozen"}, 403

  if not verify_password(password, user.password):
    return {"message": "invalid credentials"}, 401

  token = create_access_token(identity=str(user.user_id), additional_claims={"role": user.role})
  return {"access_token": token, "user": user.to_dict()}


@auth_bp.get("/me")
@jwt_required()
def me():
  user_id = int(get_jwt_identity())
  user = User.query.get(user_id)
  if not user:
    return {"message": "user not found"}, 404
  return {"user": user.to_dict()}
