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

    # --------------------------------
    # 1. Understand command
    # --------------------------------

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


    # --------------------------------
    # 2. Safety check
    # --------------------------------

    safety_result = check_safety(
        result["command"]
    )


    # --------------------------------
    # 3. Dangerous command
    # --------------------------------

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


    # --------------------------------
    # 4. Execute safe command
    # --------------------------------

    execution = execute_command(
        result["command"]
    )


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