import os
import uuid
import json

def process_uploaded_data(file_path, metadata_str):
    """
    Processes the uploaded file. For the MVP, it just confirms
    reception and generates a dataset ID.
    """
    print(f"Processing file at {file_path} with metadata: {metadata_str}")

    dataset_id = str(uuid.uuid4())
    
    metadata = {}
    if metadata_str:
        try:
            metadata = json.loads(metadata_str)
        except json.JSONDecodeError:
            print("Warning: Could not decode metadata JSON string.")
            metadata = {"error": "Invalid JSON format in metadata"}

    # In a real scenario, this would involve opening the file with
    # geopandas or rasterio, validating it, and storing its info
    # in a database along with the dataset_id.
    
    return {
        "status": "received",
        "dataset_id": dataset_id,
        "original_filename": os.path.basename(file_path),
        "received_metadata": metadata
    }
