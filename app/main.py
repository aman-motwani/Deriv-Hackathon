from flask import Flask, jsonify
from app.routes import routes

def create_app():
    """Application factory for Flask app."""
    app = Flask(__name__)
    app.config['JSON_SORT_KEYS'] = False
    
    # Register blueprints
    app.register_blueprint(routes)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'error': 'Endpoint not found', 'status': 404}), 404
    
    @app.errorhandler(500)
    def server_error(e):
        return jsonify({'error': 'Internal server error', 'status': 500}), 500
    
    @app.route('/health', methods=['GET'])
    def health():
        return jsonify({'status': 'healthy', 'message': 'AI Trading Analyst is running'}), 200
    
    return app

app = create_app()

if __name__ == '__main__':
    # Run on all interfaces for demo access (0.0.0.0:5000)
    app.run(host='0.0.0.0', port=5000, debug=True)