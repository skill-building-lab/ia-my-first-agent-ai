from flask import Flask
from flask_cors import CORS
from controllers.agent_controller import agent_bp

def create_app():
    app = Flask(__name__)
    CORS(app, resources={r"/*": {"origins": "*"}})
    app.register_blueprint(agent_bp, url_prefix="/ai")
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)