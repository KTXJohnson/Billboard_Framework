import os
import sys
import subprocess
import tempfile
import shutil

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
        return result.stdout.strip(), result.stderr.strip()
    except subprocess.CalledProcessError as e:
        return None, e.stderr

def test_git_push_task():
    """Test the git_push_task.py script with various options."""
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    git_push_task_path = os.path.join(script_dir, "git_push_task.py")

    # Create a temporary directory for testing
    temp_dir = tempfile.mkdtemp()
    try:
        print(f"Created temporary directory for testing: {temp_dir}")

        # Create a test file in the temporary directory
        test_file_path = os.path.join(temp_dir, "test_file.txt")
        with open(test_file_path, "w") as f:
            f.write("This is a test file for git_push_task.py")

        print("Testing basic functionality (no remote)...")
        # Test basic functionality (no remote)
        stdout, stderr = run_command(f"python {git_push_task_path} --directory {temp_dir}")
        if stderr:
            print(f"Error: {stderr}")
            return False

        print("Checking if git repository was initialized...")
        # Check if git repository was initialized
        git_dir = os.path.join(temp_dir, ".git")
        if not os.path.isdir(git_dir):
            print(f"Error: Git repository was not initialized in {temp_dir}")
            return False

        print("Checking if .gitignore was created...")
        # Check if .gitignore was created
        gitignore_path = os.path.join(temp_dir, ".gitignore")
        if not os.path.isfile(gitignore_path):
            print(f"Error: .gitignore was not created in {temp_dir}")
            return False

        print("Verifying .gitignore content...")
        # Read the .gitignore file
        with open(gitignore_path, "r") as f:
            gitignore_content = f.read()

        # Check for key patterns that should be present
        required_patterns = [
            # Development artifacts
            "__pycache__/", "*.py[cod]",
            # Environment files
            "venv/", "env/", ".python-version",
            # IDE specific files
            ".idea/", ".vscode/",
            # Logs
            "*.log", "logs/",
            # Local configuration
            ".env", ".env.local",
            # OS specific files
            ".DS_Store", "Thumbs.db",
            # Database files
            "*.sqlite", "*.db",
            # Credentials and secrets
            "*.pem", "*.key", "*credentials*", "*secret*", "*password*", "*token*",
            # Backup files
            "*.bak", "*.backup",
            # Personal files
            "*.personal", "personal/", "private/"
        ]

        missing_patterns = []
        for pattern in required_patterns:
            if pattern not in gitignore_content:
                missing_patterns.append(pattern)

        if missing_patterns:
            print(f"Error: The following patterns are missing from .gitignore: {', '.join(missing_patterns)}")
            return False

        print(".gitignore content verified successfully!")

        print("Checking if files were committed...")
        # Check if files were committed
        stdout, stderr = run_command("git log --oneline", cwd=temp_dir)
        if not stdout or stderr:
            print(f"Error: Files were not committed in {temp_dir}")
            return False

        print("Testing with custom commit message...")
        # Create another test file
        test_file2_path = os.path.join(temp_dir, "test_file2.txt")
        with open(test_file2_path, "w") as f:
            f.write("This is another test file for git_push_task.py")

        # Test with custom commit message
        custom_message = "Test commit message"
        stdout, stderr = run_command(f'python {git_push_task_path} --directory {temp_dir} --message "{custom_message}"')
        if stderr:
            print(f"Error: {stderr}")
            return False

        # Check if commit message was used
        stdout, stderr = run_command("git log -1 --pretty=%B", cwd=temp_dir)
        if custom_message not in stdout:
            print(f"Error: Custom commit message was not used. Got: {stdout}")
            return False

        print("All tests passed!")
        return True

    finally:
        # Clean up the temporary directory
        print(f"Cleaning up temporary directory: {temp_dir}")
        shutil.rmtree(temp_dir)

if __name__ == "__main__":
    success = test_git_push_task()
    sys.exit(0 if success else 1)
