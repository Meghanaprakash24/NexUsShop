"""
Flask application factory
"""
import os
import logging
from flask import Flask, jsonify
from app.config import config
from app.extensions import cors, jwt, bcrypt, limiter
from app.database import db_instance
from app.middleware import register_error_handlers
from app.api.v1 import products_bp


def create_app(config_name=None):
    """
    Create and configure Flask application
    
    Args:
        config_name: Configuration name (development, production, testing)
    
    Returns:
        Flask application instance
    """
    # Create Flask app
    app = Flask(__name__)
    
    # Load configuration
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    
    app.config.from_object(config[config_name])
    
    # Configure logging
    configure_logging(app)
    
    # Initialize extensions
    initialize_extensions(app)
    
    # Initialize database
    db_instance.init_app(app)
    
    # Register blueprints
    register_blueprints(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register CLI commands (optional)
    register_commands(app)
    
    # Health check endpoint
    @app.route('/health', methods=['GET'])
    def health_check():
        """Health check endpoint"""
        return jsonify({
            "status": "healthy",
            "service": "NexusShop API",
            "version": "1.0.0"
        }), 200
    
    @app.route('/', methods=['GET'])
    def index():
        """API root endpoint"""
        return jsonify({
            "message": "Welcome to NexusShop API",
            "version": "1.0.0",
            "endpoints": {
                "health": "/health",
                "products": "/api/v1/products",
                "documentation": "/api/docs (coming soon)"
            }
        }), 200
    
    return app


def configure_logging(app):
    """
    Configure application logging
    
    Args:
        app: Flask application instance
    """
    log_level = logging.DEBUG if app.config['DEBUG'] else logging.INFO
    
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Set Flask logger level
    app.logger.setLevel(log_level)
    
    # Reduce werkzeug logging in production
    if not app.config['DEBUG']:
        logging.getLogger('werkzeug').setLevel(logging.WARNING)


def initialize_extensions(app):
    """
    Initialize Flask extensions
    
    Args:
        app: Flask application instance
    """
    # Initialize CORS
    cors.init_app(
        app,
        origins=app.config['CORS_ORIGINS'],
        supports_credentials=True
    )
    
    # Initialize JWT
    jwt.init_app(app)
    
    # Initialize Bcrypt
    bcrypt.init_app(app)
    
    # Initialize rate limiter
    if app.config['RATELIMIT_ENABLED']:
        limiter.init_app(app)
        limiter.storage_uri = app.config['RATELIMIT_STORAGE_URL']
    
    app.logger.info("Extensions initialized successfully")


def register_blueprints(app):
    """
    Register Flask blueprints
    
    Args:
        app: Flask application instance
    """
    # Register API v1 blueprints
    app.register_blueprint(products_bp)
    
    app.logger.info("Blueprints registered successfully")


def register_commands(app):
    """
    Register custom CLI commands
    
    Args:
        app: Flask application instance
    """
    @app.cli.command('init-db')
    def init_db_command():
        """Initialize the database"""
        try:
            db_instance.init_app(app)
            print("Database initialized successfully!")
        except Exception as e:
            print(f"Error initializing database: {str(e)}")
    
    @app.cli.command('create-indexes')
    def create_indexes_command():
        """Create database indexes"""
        try:
            db_instance._create_indexes()
            print("Database indexes created successfully!")
        except Exception as e:
            print(f"Error creating indexes: {str(e)}")
