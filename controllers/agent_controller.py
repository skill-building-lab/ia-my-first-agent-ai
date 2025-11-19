from flask import Blueprint, request, jsonify
from services.agent_service import run_agent

agent_bp = Blueprint("agent_bp", __name__)

@agent_bp.route("/agent", methods=["POST"])
def agent():
    try:
        content = request.get_json()
        model = content["model"]
        question = content["question"]
        data = content["data"]
        data_context = content["dataContext"]

        if not isinstance(data, list):
            return jsonify({"error": "the format must be a list of objects"}), 400
        
        result = run_agent(question, data, data_context, model)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 200