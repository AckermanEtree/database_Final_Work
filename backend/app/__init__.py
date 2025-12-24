from flask import Flask
from .config import DevelopmentConfig
from .extensions import init_extensions
from .routes import register_blueprints


def create_app():
  app = Flask(__name__)
  app.config.from_object(DevelopmentConfig)

  init_extensions(app)
  register_blueprints(app)

  @app.get("/api/health")
  def health_check():
    return {"status": "ok"}

  return app
