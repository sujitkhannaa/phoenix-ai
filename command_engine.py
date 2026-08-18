# command_engine.py

def understand_command(natural_language_text):
    """
    Analyzes natural language text to determine the user's intent 
    and map it to a specific terminal/Git command.
    """
    
    # Clean the input: lowercase and remove extra spaces
    text = natural_language_text.lower().strip()
    # ---------------------------------------------------------
    # Help / Command Manual
    # ---------------------------------------------------------
    if any(phrase in text for phrase in ["commands", "help", "what can you do", "list commands", "supported commands"]):
        return {
            "intent": "show_help",
            "command": (
                "echo ================================================== & "
                "echo          DEVVOICE AI COMMAND MANUAL              & "
                "echo ================================================== & "
                "echo 1. Check Status                                   & "
                "echo    - Example: 'show GitHub status'                & "
                "echo 2. View Commit History                            & "
                "echo    - Example: 'show me recent commits'            & "
                "echo 3. Create Branch                                  & "
                "echo    - Example: 'create branch feature-login'       & "
                "echo 4. Switch Branch                                 & "
                "echo    - Example: 'switch to branch sujit'            & "
                "echo 5. Initialize Repository                         & "
                "echo    - Example: 'create repository'                 & "
                "echo 6. Create Any File                               & "
                "echo    - Example: 'create a JS file called app'       & "
                "echo 7. Read File Contents                            & "
                "echo    - Example: 'read the file called sujit.py'     & "
                "echo 8. List Files by Type                            & "
                "echo    - Example: 'show all JS files'                 & "
                "echo 9. Delete File (Triggers Safety Engine)          & "
                "echo    - Example: 'delete the JS file called app'     & "
                "echo 10. Raw Git Pass-Through                         & "
                "echo    - Example: 'run git log --graph'             & "
                "echo =================================================="
            ),
            "description": "Displays the complete manual of supported DevVoice AI commands and examples."
        }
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
       # Switch to a different branch
    if "switch to branch" in text or "checkout branch" in text or "go to branch" in text:
        words = text.split()
        branch_name = None
        
        try:
            branch_index = words.index("branch")
            # Grab the word immediately after "branch"
            if branch_index + 1 < len(words):
                branch_name = words[branch_index + 1]
        except ValueError:
            pass
            
        if branch_name:
            return {
                "intent": "git_checkout",
                "command": f"git checkout {branch_name}",
                "description": f"Switches the working directory to the '{branch_name}' branch."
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
    # ---------------------------------------------------------
    # Universal File Management Engine
    # ---------------------------------------------------------
    
    # 1. UNIVERSAL CREATE: e.g., "create a js file called script" or "make a html file named index"
    if "create" in text or "make" in text:
        words = text.split()
        file_name = "main.txt" # default fallback
        ext = "txt"            # default extension
        
        # Detect common file type mentions
        if "python" in text or "py" in text: ext = "py"
        elif "javascript" in text or "js" in text: ext = "js"
        elif "html" in text: ext = "html"
        elif "css" in text: ext = "css"
        elif "json" in text: ext = "json"
        elif "text" in text or "txt" in text: ext = "txt"
        
        # Extract the specific name after "called" or "named"
        if "called" in words or "named" in words:
            try:
                marker = "called" if "called" in words else "named"
                idx = words.index(marker)
                if idx + 1 < len(words):
                    file_name = words[idx + 1]
            except ValueError:
                pass
                
        # Clean up punctuation if captured
        file_name = file_name.strip(".,'\"")
        
        # Ensure it has the correct extension
        if not file_name.endswith(f".{ext}"):
            file_name = f"{file_name}.{ext}"
            
        return {
            "intent": "universal_create_file",
            "command": f"echo /* Created by DevVoice AI */ > {file_name}",
            "description": f"Creates a new {ext.upper()} file named '{file_name}'."
        }

    # 2. UNIVERSAL DELETE: e.g., "delete the js file called script"
    if "delete" in text or "remove" in text:
        words = text.split()
        file_name = "main.txt"
        ext = "txt"
        
        if "python" in text or "py" in text: ext = "py"
        elif "javascript" in text or "js" in text: ext = "js"
        elif "html" in text: ext = "html"
        elif "css" in text: ext = "css"
        elif "json" in text: ext = "json"
        elif "text" in text or "txt" in text: ext = "txt"
        
        if "called" in words or "named" in words:
            try:
                marker = "called" if "called" in words else "named"
                idx = words.index(marker)
                if idx + 1 < len(words):
                    file_name = words[idx + 1]
            except ValueError:
                pass
                
        file_name = file_name.strip(".,'\"")
        if not file_name.endswith(f".{ext}"):
            file_name = f"{file_name}.{ext}"
            
        return {
            "intent": "universal_delete_file",
            "command": f"del {file_name}",
            "description": f"Deletes the file named '{file_name}'."
        }

    # 3. UNIVERSAL LIST: e.g., "list html files" or "show all js files"
    if any(w in text for w in ["list", "show", "find"]) and ("file" in text or "files" in text):
        target_ext = "*.py" # default
        
        if "javascript" in text or "js" in text: target_ext = "*.js"
        elif "html" in text: target_ext = "*.html"
        elif "css" in text: target_ext = "*.css"
        elif "json" in text: target_ext = "*.json"
        elif "text" in text or "txt" in text: target_ext = "*.txt"
        elif "python" in text or "py" in text: target_ext = "*.py"
        elif "all" in text: target_ext = "*.*"
        
        return {
            "intent": "universal_list_files",
            "command": f'git ls-files "{target_ext}"',
            "description": f"Lists all files matching {target_ext} in the repository."
        }
        # ---------------------------------------------------------
    # 5. The "Catch-All" Pass-Through (Unlocks all of Git)
    # ---------------------------------------------------------
    
    # If the user says exactly "run git..." or "execute git..."
    if text.startswith("run git ") or text.startswith("execute git "):
        
        # Remove the "run " or "execute " part so we are left with the pure command
        # Example: "run git push origin main" becomes "git push origin main"
        extracted_command = text.replace("run ", "").replace("execute ", "").strip()
        
        return {
            "intent": "generic_git_command",
            "command": extracted_command,
            "description": f"Directly executing the custom command: {extracted_command}"
        }
        # ---------------------------------------------------------
    # 6. Search and Filter Commands
    # ---------------------------------------------------------
    
    # List all Python files in the Git repository
    if any(word in text for word in ["list", "show", "find"]) and "python files" in text:
        return {
            "intent": "git_list_python_files",
            # 'git ls-files' lists tracked files, and "*.py" filters for Python
            "command": 'git ls-files "*.py"',
            "description": "Lists all Python (.py) files currently tracked by Git."
        }
        # UNIVERSAL READ/VIEW FILE: e.g., "read the file called sujit.py" or "show contents of script.js"
    if any(w in text for w in ["read", "view", "show", "display"]) and ("file" in text or "contents" in text or "code" in text):
        words = text.split()
        file_name = "main.py"  # Default fallback
        
        # Try to find the file name after "called" or "named"
        if "called" in words or "named" in words:
            try:
                marker = "called" if "called" in words else "named"
                idx = words.index(marker)
                if idx + 1 < len(words):
                    file_name = words[idx + 1]
            except ValueError:
                pass
        else:
            # Fallback: scan words for something that looks like a filename (contains a dot)
            for word in words:
                if "." in word and not word.startswith("."):
                    file_name = word
                    break
                    
        # Clean up any trailing punctuation
        file_name = file_name.strip(".,'\"")
        
        return {
            "intent": "universal_read_file",
            # 'type' is the Windows command to print file contents to the terminal
            "command": f"type {file_name}",
            "description": f"Displays the contents of the file '{file_name}'."
        }

    # ---------------------------------------------------------
    # Default Fallback
    # ---------------------------------------------------------
    return {
        "intent": "unknown",
        "command": None,
        "description": "Sorry, I didn't understand that command or it's not currently supported."
    }