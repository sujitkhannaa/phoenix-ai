from safety import check_safety


commands = [
    "git status",
    "git branch",
    "git checkout main",
    "git reset --hard",
    "git push --force",
    "git branch -D payment",
    "rm -rf test"
]


for command in commands:

    result = check_safety(command)

    print("\nCOMMAND:", command)
    print("RISK:", result["risk"])
    print(
        "CONFIRMATION:",
        result["requires_confirmation"]
    )
    print("REASON:", result["reason"])