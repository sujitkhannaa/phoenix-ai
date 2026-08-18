# safety.py

DANGEROUS_PATTERNS = [
    "git reset --hard",
    "git push --force",
    "git push -f",
    "git branch -d",
    "git branch -D",
    "rm -rf",
    "rmdir",
    "del ",
    "format ",
]


def check_safety(command):

    if not command:
        return {
            "risk": "unknown",
            "requires_confirmation": False,
            "reason": "No command was provided."
        }

    command_lower = command.lower().strip()

    # Check dangerous patterns
    for pattern in DANGEROUS_PATTERNS:

        if pattern in command_lower:

            return {
                "risk": "dangerous",
                "requires_confirmation": True,
                "reason": (
                    "This command can modify or delete "
                    "important files or Git data."
                )
            }

    # Medium-risk commands
    medium_patterns = [
        "git checkout",
        "git switch",
        "git pull",
        "git merge"
    ]

    for pattern in medium_patterns:

        if pattern in command_lower:

            return {
                "risk": "medium",
                "requires_confirmation": False,
                "reason": (
                    "This command changes repository state "
                    "but is not normally destructive."
                )
            }

    # Everything else
    return {
        "risk": "safe",
        "requires_confirmation": False,
        "reason": "This command is considered safe."
    }