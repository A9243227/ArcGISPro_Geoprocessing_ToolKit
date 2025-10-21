from flask import request, jsonify
from . import derg_bp

@derg_bp.route('/status')
def status():
    return jsonify({"status": "DERG module is running"})

# We will add the actual API endpoints here in the upcoming weeks.
# For example:
# @derg_bp.route('/upload', methods=['POST'])
# def upload_data():
#     # Logic for file upload
#     pass
