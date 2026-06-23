"""
API routes module containing blueprint definitions and route handlers.
"""
from flask import Blueprint, jsonify, request

api_bp = Blueprint('api', __name__)

@api_bp.route('/')
def home():
    """
    Root endpoint.
    
    Returns:
        str: A simple welcome message.
    """
    return "Welcome to Flask API!"

@api_bp.route('/student', methods=['GET'])
def student():
    """
    GET endpoint that returns student details in JSON format.
    
    Returns:
        Response: JSON representation of student details.
    """
    return jsonify({
        "name": "Shrey",
        "course": "Python Internship",
        "status": "Active"
    })

@api_bp.route('/add', methods=['POST'])
def add():
    """
    POST endpoint that receives JSON data and echoes it back.
    
    Requires:
        Content-Type: application/json header in the request.
        
    Returns:
        Response: JSON confirmation message along with the received payload.
    """
    # Parse incoming JSON data; silent=True prevents throwing 400 bad request if it's empty/invalid JSON
    data = request.get_json(silent=True)
    
    if data is None:
        return jsonify({
            "error": "Bad Request",
            "message": "Content-Type must be application/json and request body must contain valid JSON"
        }), 400
        
    return jsonify({
        "message": "Data received",
        "your_data": data
    }), 200
