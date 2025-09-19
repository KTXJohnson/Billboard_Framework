import os
import subprocess
import sys
import argparse
from datetime import datetime

DEFAULT_REMOTE = "https://github.com/KTXJohnson/Billboard_Framework.git"

def run_command(command, cwd=None):
    """Run a shell command and return the output."""
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            check=True,
            text=True,
            capture_output=True,
            shell=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {command}")
        print(f"Error message: {e.stderr}")
        sys.exit(1)

def is_git_repo(directory):
    """Check if the directory is a git repository."""
    return os.path.isdir(os.path.join(directory, ".git"))

def init_git_repo(directory):
    """Initialize a git repository in the directory."""
    print(f"Initializing git repository in {directory}...")
    run_command("git init", cwd=directory)
    # Ensure default branch is 'main'
    try:
        run_command("git branch -M main", cwd=directory)
    except SystemExit:
        # If renaming fails (e.g., no commits yet), it's okay; it will be set after first commit
        pass
    print("Git repository initialized successfully.")

def create_gitignore(directory):
    """Create a .gitignore file with common Python patterns."""
    gitignore_path = os.path.join(directory, ".gitignore")

    # Common patterns to ignore for Python projects
    gitignore_content = """# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# Distribution / packaging
dist/
build/
*.egg-info/

# Virtual environments
venv/
env/
ENV/
.python-version

# IDE specific files
.idea/
.vscode/
*.swp
*.swo
.project
.pydevproject
.settings/
*.sublime-workspace
*.sublime-project

# Logs
*.log
logs/
log/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# Local configuration
.env
.env.local
.env.development.local
.env.test.local
.env.production.local
config.local.js
config.dev.js
*.local.yml
*.local.yaml
local_settings.py

# Jupyter Notebook
.ipynb_checkpoints

# OS specific
.DS_Store
Thumbs.db
desktop.ini
*.lnk
$RECYCLE.BIN/
Icon?

# Database files
*.sqlite
*.sqlite3
*.db
*.sql
*.bak

# Credentials and secrets
*.pem
*.key
*.cert
*.p12
*credentials*
*secret*
*password*
*token*
*auth*
*apikey*
*api_key*
*api-key*

# Backup files
*~
*.bak
*.backup
*.old
*.orig
*.tmp
*.temp
.*.swp
.~lock.*

# Personal files
*.personal
personal/
private/
"""

    with open(gitignore_path, "w") as f:
        f.write(gitignore_content)

    print(f"Created .gitignore file at {gitignore_path}")

def stage_files(directory):
    """Add all files to git staging."""
    print("Adding files to git staging...")
    run_command("git add .", cwd=directory)
    print("Files added to staging successfully.")

def commit_changes(directory, message=None):
    """Commit staged changes with a message."""
    if not message:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        message = f"Automatic commit at {timestamp}"

    print(f"Committing changes with message: '{message}'...")
    run_command(f'git commit -m "{message}"', cwd=directory)
    print("Changes committed successfully.")

def configure_remote(directory, remote_url=None):
    """Configure the remote repository."""
    if not remote_url:
        print("No remote URL provided. Skipping remote configuration.")
        return False

    # Check if remote already exists
    try:
        remotes = run_command("git remote", cwd=directory)
        if "origin" in remotes.split():
            current_url = run_command("git remote get-url origin", cwd=directory)
            if current_url == remote_url:
                print(f"Remote 'origin' already configured with URL: {remote_url}")
                return True
            else:
                print(f"Updating remote 'origin' URL from {current_url} to {remote_url}...")
                run_command(f'git remote set-url origin "{remote_url}"', cwd=directory)
                print("Remote URL updated successfully.")
                return True
        else:
            print(f"Adding remote 'origin' with URL: {remote_url}...")
            run_command(f'git remote add origin "{remote_url}"', cwd=directory)
            print("Remote added successfully.")
            return True
    except Exception as e:
        print(f"Error configuring remote: {e}")
        return False

def push_to_remote(directory, branch="main"):
    """Push changes to the remote repository."""
    print(f"Pushing changes to remote branch '{branch}'...")
    try:
        run_command(f"git push -u origin {branch}", cwd=directory)
        print("Changes pushed successfully.")
        return True
    except Exception as e:
        print(f"Error pushing to remote: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Git Push Task for Billboard Framework")
    parser.add_argument("--remote", help="Remote repository URL")
    parser.add_argument("--message", help="Commit message")
    parser.add_argument("--branch", default="main", help="Branch to push to (default: main)")
    parser.add_argument("--directory", default=os.path.dirname(os.path.abspath(__file__)), 
                        help="Directory to run git commands in (default: script location)")
    args = parser.parse_args()

    directory = args.directory

    # Ensure the directory exists
    if not os.path.isdir(directory):
        print(f"Error: Directory {directory} does not exist.")
        sys.exit(1)

    # Check if it's a git repository, if not initialize it
    if not is_git_repo(directory):
        init_git_repo(directory)
        create_gitignore(directory)

    # Stage files
    stage_files(directory)

    # Commit changes
    commit_changes(directory, args.message)

    # Determine remote URL
    repo_dir_default = os.path.dirname(os.path.abspath(__file__))
    if args.remote:
        remote_url = args.remote
    else:
        # Only default to the preset remote when operating on the script's own directory
        if os.path.abspath(directory) == repo_dir_default:
            remote_url = DEFAULT_REMOTE
        else:
            remote_url = None

    # Ensure branch is 'main' before first push (in case of fresh repo)
    try:
        run_command("git branch -M main", cwd=directory)
    except SystemExit:
        pass

    # Configure remote and push
    if remote_url:
        configured = configure_remote(directory, remote_url)
        if configured:
            push_to_remote(directory, args.branch)
        else:
            print("Failed to configure remote. Skipping push.")
    else:
        print("No remote URL provided and no default available. Skipping push to remote.")

if __name__ == "__main__":
    main()
