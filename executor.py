# executor.py
import subprocess

ALLOWED_COMMANDS = {
    "git status",
    "git branch",
    "git log --oneline -10",
    "git status --short",
}


def execute_command(command):
    """Safely execute an approved command."""
    if command not in ALLOWED_COMMANDS:
        return {
            "success": False,
            "output": "Command is not allowed by the execution policy.",
        }

    try:
        # shell=True allows Windows to properly locate and run git
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=10,
        )

        output = result.stdout
        if result.stderr:
            output += ("\n" if output else "") + result.stderr

        return {"success": result.returncode == 0, "output": output.strip()}

    except subprocess.TimeoutExpired:
        return {"success": False, "output": "Command timed out."}
    except Exception as error:
        return {"success": False, "output": f"Execution error: {error}"}