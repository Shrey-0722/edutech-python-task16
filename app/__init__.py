"""
Application Factory module.
Initializes the Flask application with the given configuration.
"""
from flask import Flask
from app.config import config_by_name

def create_app(config_name: str = 'development') -> Flask:
    """
    Application factory function.
    
    Args:
        config_name (str): The configuration environment to load.
        
    Returns:
        Flask: The configured Flask application instance.
    """
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config_by_name[config_name])
    
    # Register blueprints
    from app.routes import api_bp
    app.register_blueprint(api_bp)
    
    return app
