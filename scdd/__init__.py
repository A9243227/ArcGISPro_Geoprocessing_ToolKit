# This file makes the 'scdd' directory a Python package
# and can be used to define the blueprint.

from flask import Blueprint

scdd_bp = Blueprint(
    'scdd_bp', 
    __name__,
    template_folder='templates',
    static_folder='static'
)

# Import the routes to ensure they are registered with the blueprint
from . import routes
