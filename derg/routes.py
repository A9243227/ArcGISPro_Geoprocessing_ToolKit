import os
from flask import request, jsonify, current_app
from werkzeug.utils import secure_filename
from . import derg_bp
from . import services

ALLOWED_EXTENSIONS = {'zip', 'geojson', 'json'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@derg_bp.route('/status')
def status():
    return jsonify({"status": "DERG module is running"})

@derg_bp.route('/upload', methods=['POST'])
def upload_data():
    """
    Handles file uploads. Expects a multipart/form-data request.
    The form should have a 'file' part for the geospatial data
    and an optional 'metadata' part for a JSON string.
    """
    if 'file' not in request.files:
        return jsonify({"error": "No file part in the request"}), 400
    
    file = request.files['file']

    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        upload_folder = current_app.config['UPLOAD_FOLDER']
        
        if not os.path.exists(upload_folder):
            os.makedirs(upload_folder)
            
        filepath = os.path.join(upload_folder, filename)
        file.save(filepath)

        # For now, we'll just return a success message.
        # In the future, this will call a service function to process the file.
        result = services.process_uploaded_data(filepath, request.form.get('metadata'))

        return jsonify({
            "message": "File uploaded successfully",
            "filename": filename,
            "filepath": filepath,
            "result": result
        }), 201
    else:
        return jsonify({"error": "File type not allowed"}), 400
