from flask import jsonify
from . import scdd_bp

@scdd_bp.route('/status')
def status():
    return jsonify({"status": "SCDD module is running"})

# API endpoints for SCDD will be added here in the future.
