import os
import sys
from flask import Flask
from flask_cors import CORS

# Add the project root directory to the Python path
project_root = os.path.abspath(os.path.dirname(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Import blueprints
from derg.routes import derg_bp
from scdd.routes import scdd_bp

def create_app():
    """Create and configure an instance of the Flask application."""
    app = Flask(__name__, instance_relative_config=True)
    
    # Enable CORS for all domains on all routes
    CORS(app)

    # Load the default configuration
    app.config.from_object('config.DefaultConfig')

    # Load the instance-specific configuration
    app.config.from_pyfile('config.py', silent=True)

    # Register blueprints
    app.register_blueprint(derg_bp, url_prefix='/api/derg')
    app.register_blueprint(scdd_bp, url_prefix='/api/scdd')

    @app.route('/health')
    def health_check():
        return "OK"

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
