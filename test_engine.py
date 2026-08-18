from command_engine import understand_command


commands = [
    "show git status",
    "show all branches",
    "create a branch called payment",
    "switch to main",
    "show commit history",
    "show modified files",
    "delete branch payment",
    "git reset hard",
    "hello developer"
]


for command in commands:

    result = understand_command(command)

    print("\nUSER:", command)
    print("INTENT:", result["intent"])
    print("COMMAND:", result["command"])
    print("RISK:", result["risk"])