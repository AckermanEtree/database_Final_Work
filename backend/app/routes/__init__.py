from flask import Flask
from .auth import auth_bp
from .category import category_bp
from .product import product_bp
from .order import order_bp
from .cart import cart_bp
from .favorite import favorite_bp
from .complaint import complaint_bp
from .admin import admin_bp


def register_blueprints(app: Flask):
  app.register_blueprint(auth_bp, url_prefix="/api/auth")
  app.register_blueprint(category_bp, url_prefix="/api/categories")
  app.register_blueprint(product_bp, url_prefix="/api/products")
  app.register_blueprint(order_bp, url_prefix="/api/orders")
  app.register_blueprint(cart_bp, url_prefix="/api/cart")
  app.register_blueprint(favorite_bp, url_prefix="/api/favorites")
  app.register_blueprint(complaint_bp, url_prefix="/api/complaints")
  app.register_blueprint(admin_bp, url_prefix="/api/admin")
