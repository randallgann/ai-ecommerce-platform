"""Flask application factory."""

from flask import Flask
from config import Config


def create_app(config_class=Config):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize sample data
    with app.app_context():
        from app.services.inventory import init_sample_data
        init_sample_data()

    # Register blueprints
    from app.routes.shop import shop_bp
    from app.routes.cart import cart_bp
    from app.routes.api import api_bp
    from app.routes.admin import admin_bp

    app.register_blueprint(shop_bp)
    app.register_blueprint(cart_bp, url_prefix='/cart')
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    return app
