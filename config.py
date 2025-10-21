import os

class DefaultConfig:
    """Default application configuration."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'a-default-secret-key-that-should-be-changed')
    DEBUG = True
    
    # Define the upload folder for temporary files
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'instance', 'uploads')
    
    # Ensure the upload folder exists
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
