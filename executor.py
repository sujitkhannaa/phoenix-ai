import subprocess

# We now use prefixes so we can accept dynamic branch names
ALLOWED_PREFIXES = [
    "git status",
    "git branch",
    "git log",
    "git init"
]

def execute_command(command):
    """Safely execute an approved command."""
    
    # Check if the command starts with any of the allowed prefixes
    if not any(command.startswith(prefix) for prefix in ALLOWED_PREFIXES):
        return {
            "success": False,
            "output": f"Command '{command}' is not allowed by the execution policy."
        }

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout
        if result.stderr:
            output += "\n" + result.stderr

        return {
            "success": result.returncode == 0,
            "output": output.strip()
        }

    except subprocess.TimeoutExpired:
        return {"success": False, "output": "Command timed out."}
    except Exception as error:
        return {"success": False, "output": f"Execution error: {error}"}