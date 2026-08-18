# command_engine.py

def understand_command(natural_language_text):
    """
    Analyzes natural language text to determine the user's intent 
    and map it to a specific terminal/Git command.
    """
    
    # Clean the input: lowercase and remove extra spaces
    text = natural_language_text.lower().strip()
    
    # ---------------------------------------------------------
    # 1. Status & Info Commands
    # ---------------------------------------------------------
    if any(word in text for word in ["status", "what's going on", "current state"]):
        return {
            "intent": "git_status",
            "command": "git status",
            "description": "Checks the current state of the working directory and staging area."
        }
        
    if "short status" in text or "brief status" in text:
        return {
            "intent": "git_status_short",
            "command": "git status --short",
            "description": "Shows a concise view of the repository status."
        }
        
    if any(word in text for word in ["history", "commits", "log"]):
        return {
            "intent": "git_log",
            "command": "git log --oneline -10",
            "description": "Displays the last 10 commits in a condensed format."
        }

    # ---------------------------------------------------------
    # 2. Branching Commands
    # ---------------------------------------------------------
    if "all branches" in text or "list branches" in text or ("show" in text and "branch" in text):
        return {
            "intent": "git_branch_list",
            "command": "git branch",
            "description": "Lists all local branches in the repository."
        }
        
    # Smart detection for deleting a branch
    if "delete" in text and "branch" in text:
        # Try to extract the branch name
        words = text.split()
        branch_name = None
        
        # Look for the word after "branch"
        try:
            branch_index = words.index("branch")
            if branch_index + 1 < len(words):
                branch_name = words[branch_index + 1]
        except ValueError:
            pass
            
        if branch_name:
            return {
                "intent": "git_delete_branch",
                "command": f"git branch -d {branch_name}",
                "description": f"Deletes the local branch named '{branch_name}'."
            }
    # ---------------------------------------------------------
    # 3. Creation Commands (Repos and Branches)
    # ---------------------------------------------------------
    
    # Initialize a new repository
    if "create repository" in text or "initialize repository" in text or "git init" in text:
        return {
            "intent": "git_init",
            "command": "git init",
            "description": "Initializes a brand new Git repository in the current folder."
        }

    # Create a new branch
    if "create branch" in text or "new branch" in text or "make a branch" in text:
        # Try to extract the branch name just like we did for deleting
        words = text.split()
        branch_name = None
        
        try:
            branch_index = words.index("branch")
            if branch_index + 1 < len(words):
                branch_name = words[branch_index + 1]
        except ValueError:
            pass
            
        if branch_name:
            return {
                "intent": "git_create_branch",
                "command": f"git branch {branch_name}",
                "description": f"Creates a new local branch named '{branch_name}'."
            }

    # ---------------------------------------------------------
    # Default Fallback
    # ---------------------------------------------------------
    return {
        "intent": "unknown",
        "command": None,
        "description": "Sorry, I didn't understand that command or it's not currently supported."
    }