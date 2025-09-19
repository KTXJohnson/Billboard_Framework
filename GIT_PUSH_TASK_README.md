# Git Push Task for Billboard Framework

This script automates the process of initializing a Git repository, adding files, committing changes, and pushing to a remote repository for the Billboard Framework project.

## Features

- Automatically initializes a Git repository if one doesn't exist
- Creates a comprehensive .gitignore file to prevent local and sensitive files from being committed
- Stages all files in the directory
- Commits changes with a custom message or automatic timestamp
- Configures a remote repository
- Pushes changes to the remote repository

## Requirements

- Python 3.6 or higher
- Git installed and accessible from the command line

## Usage

### Basic Usage

To run the script with default settings (commit with timestamp, no remote push):

```bash
python git_push_task.py
```

### With Custom Commit Message

To specify a custom commit message:

```bash
python git_push_task.py --message "origin main"
```

### Push to Remote Repository

To push changes to the official target repository (default):

```bash
python git_push_task.py
```

This will use the default remote https://github.com/KTXJohnson/Billboard_Framework.git.

To override and push to a different repository:

```bash
python git_push_task.py --remote https://github.com/username/Billboard_Framework.git
```

### Specify Branch

To push to a specific branch (default is 'main'):

```bash
python git_push_task.py --remote "https://github.com/username/Billboard_Framework.git" --branch "develop"
```

### Specify Directory

To run the script on a different directory:

```bash
python git_push_task.py --directory C:\Users\midwe\PycharmProjects\PythonProject2\Billboard_Framework
```

### All Options Combined

```bash
python git_push_task.py --remote "https://github.com/username/Billboard_Framework.git" --message "Your commit message" --branch "develop" --directory "C:\path\to\your\directory"
```

## GitHub Repository Setup

To set up a GitHub repository for the Billboard Framework:

1. Go to GitHub (https://github.com/) and sign in to your account
2. Click the "+" icon in the top right corner and select "New repository"
3. Enter "Billboard_Framework" as the repository name
4. Add a description (optional)
5. Choose whether the repository should be public or private
6. Do NOT initialize the repository with a README, .gitignore, or license (since we already have these files locally)
7. Click "Create repository"
8. After creating the repository, run the script with the remote URL:

```bash
python git_push_task.py --remote "https://github.com/username/Billboard_Framework.git"
```

## .gitignore Configuration

The script automatically creates a comprehensive .gitignore file that prevents the following categories of files from being committed:

- **Development artifacts**: Byte-compiled files, distribution packages, build directories
- **Environment files**: Virtual environments, local Python version files
- **IDE specific files**: Configuration for various IDEs (VS Code, PyCharm, Eclipse, Sublime)
- **Logs**: Various log files and log directories
- **Local configuration**: Environment variables, local settings, development configs
- **OS specific files**: System files like .DS_Store, Thumbs.db, desktop.ini
- **Database files**: SQLite databases, SQL dumps, database backups
- **Credentials and secrets**: Keys, certificates, credentials, passwords, tokens, API keys
- **Backup files**: Temporary files, backups, original files from merges
- **Personal files**: Files marked as personal or in private directories

This ensures that no local or sensitive information is accidentally committed to the repository.

## Post-push execution (GitHub Actions)

A GitHub Actions workflow is included at .github/workflows/billboard_ci.yml. After you push to the main branch, GitHub will automatically:

- Check out the repository
- Set up Python 3.11
- Optionally install dependencies from requirements.txt (if present)
- Run a sanity check
- Execute Billboard_Framework/post_push_run.py if present; otherwise it will try main.py at the project root

You can manually trigger the workflow from the Actions tab using the "Run workflow" button as well.

## Troubleshooting

If you encounter any issues:

1. Ensure Git is installed and properly configured
2. Check that you have the necessary permissions for the directory
3. Verify that the remote URL is correct
4. If you get authentication errors, make sure your Git credentials are set up correctly

## License

This script is part of the Billboard Framework project and is subject to the same license terms.
