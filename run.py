"""
Main entry point for running the Flask application.
"""
from app import create_app

app = create_app('development')

if __name__ == '__main__':
    # Start the Flask development server on host '0.0.0.0' and port 5000
    app.run(host="0.0.0.0", port=5000)
