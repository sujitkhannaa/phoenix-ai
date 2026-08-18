import re


def understand_command(text):
    """
    Converts natural-language developer commands
    into structured commands.
    """

    text = text.lower().strip()

    # -----------------------------
    # GIT STATUS
    # -----------------------------
    if (
        "git status" in text
        or "show git status" in text
        or "check git status" in text
        or "show status" in text
    ):
        return {
            "intent": "git_status",
            "command": "git status",
            "risk": "safe",
            "description": "Show the current Git status"
        }

    # -----------------------------
    # GIT BRANCH LIST
    # -----------------------------
    if (
        "show all branches" in text
        or "list branches" in text
        or "show branches" in text
        or "list all branches" in text
    ):
        return {
            "intent": "git_branch_list",
            "command": "git branch",
            "risk": "safe",
            "description": "List all Git branches"
        }

    # -----------------------------
    # CREATE BRANCH
    # -----------------------------
    branch_match = re.search(
        r"(?:create|make|new)\s+(?:a\s+)?branch\s+(?:called|named)?\s*([a-zA-Z0-9_-]+)",
        text
    )

    if branch_match:

        branch_name = branch_match.group(1)

        return {
            "intent": "git_create_branch",
            "command": f"git checkout -b {branch_name}",
            "risk": "safe",
            "description": f"Create and switch to branch '{branch_name}'"
        }

    # -----------------------------
    # SWITCH BRANCH
    # -----------------------------
    switch_match = re.search(
        r"(?:switch|checkout|change)\s+(?:to\s+)?(?:branch\s+)?([a-zA-Z0-9_-]+)",
        text
    )

    if switch_match:

        branch_name = switch_match.group(1)

        return {
            "intent": "git_switch_branch",
            "command": f"git checkout {branch_name}",
            "risk": "medium",
            "description": f"Switch to branch '{branch_name}'"
        }

    # -----------------------------
    # GIT LOG
    # -----------------------------
    if (
        "show git log" in text
        or "show commit history" in text
        or "show commits" in text
    ):
        return {
            "intent": "git_log",
            "command": "git log --oneline -10",
            "risk": "safe",
            "description": "Show the latest Git commits"
        }

    # -----------------------------
    # MODIFIED FILES
    # -----------------------------
    if (
        "show modified files" in text
        or "which files are modified" in text
        or "show changed files" in text
    ):
        return {
            "intent": "git_modified_files",
            "command": "git status --short",
            "risk": "safe",
            "description": "Show modified files"
        }

    # -----------------------------
    # DELETE BRANCH
    # -----------------------------
    delete_match = re.search(
        r"(?:delete|remove)\s+(?:the\s+)?branch\s+([a-zA-Z0-9_-]+)",
        text
    )

    if delete_match:

        branch_name = delete_match.group(1)

        return {
            "intent": "git_delete_branch",
            "command": f"git branch -d {branch_name}",
            "risk": "dangerous",
            "description": f"Delete branch '{branch_name}'"
        }

    # -----------------------------
    # RESET HARD
    # -----------------------------
    if (
        "git reset hard" in text
        or "hard reset" in text
    ):
        return {
            "intent": "git_reset_hard",
            "command": "git reset --hard",
            "risk": "dangerous",
            "description": "Discard working-tree changes"
        }

    # -----------------------------
    # UNKNOWN COMMAND
    # -----------------------------
    return {
        "intent": "unknown",
        "command": None,
        "risk": "unknown",
        "description": "I could not safely understand this command."
    }