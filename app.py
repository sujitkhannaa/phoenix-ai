from flask import Flask, render_template, request, jsonify
from command_engine import understand_command
from safety import check_safety
from executor import execute_command

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/command", methods=["POST"])
def command():
    data = request.get_json()
    
    user_command = data.get("command", "")
    is_confirmed = data.get("confirmed", False)
    exact_git_command = data.get("exact_git_command", "")

    # ---------------------------------------------------------
    # 1. If user clicked YES on a dangerous command
    # ---------------------------------------------------------
    if is_confirmed and exact_git_command:
        execution = execute_command(exact_git_command)
        return jsonify({
            "success": execution["success"],
            "command": exact_git_command,
            "risk": "dangerous",
            "requires_confirmation": False,
            "output": execution["output"]
        })

    # ---------------------------------------------------------
    # 2. Normal Flow (NLP -> Safety Check)
    # ---------------------------------------------------------
    result = understand_command(user_command)

    if not result["command"]:
        return jsonify({
            "success": False,
            "user_command": user_command,
            "intent": result["intent"],
            "command": None,
            "risk": "unknown",
            "requires_confirmation": False,
            "description": result["description"]
        })

    safety_result = check_safety(result["command"])

    # If it is dangerous AND hasn't been confirmed yet -> Stop and Ask
    if safety_result["requires_confirmation"]:
        return jsonify({
            "success": True,
            "user_command": user_command,
            "intent": result["intent"],
            "command": result["command"],
            "risk": safety_result["risk"],
            "requires_confirmation": True,
            "description": result["description"],
            "safety_reason": safety_result["reason"]
        })

    # If it is safe -> Execute immediately
    execution = execute_command(result["command"])

    return jsonify({
        "success": execution["success"],
        "user_command": user_command,
        "intent": result["intent"],
        "command": result["command"],
        "risk": safety_result["risk"],
        "requires_confirmation": False,
        "description": result["description"],
        "output": execution["output"]
    })

if __name__ == "__main__":
    app.run(debug=True)