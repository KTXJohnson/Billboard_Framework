# AI Billboard Framework

A modular framework for triggering introspection at the LLM level, validating intentions through self-assessment prompts, and providing feedback loops to adjust responses.

## Overview

The AI Billboard Framework is designed to:
1. **Trigger introspection** at the LLM level
2. Validate intentions through self-assessment prompts
3. Provide feedback loops to adjust responses

The framework is implemented in both Python and C# to support a wide range of applications.

## Python Implementation

### Requirements
- Python 3.6+
- json (standard library)
- datetime (standard library)

### Usage

```python
from billboard_framework import IntrospectionEngine, Billboard

# Initialize the engine
engine = IntrospectionEngine(name="Custom Billboard Name")  # Name is optional

# Create a billboard
billboard = Billboard(engine)

# Display prompts and process responses
results = billboard.display()

# Save logs
engine.save_logs(filename="custom_logs.json")  # Filename is optional
```

## C# Implementation

### Requirements
- .NET Framework or .NET Core
- Newtonsoft.Json package

### Usage

```csharp
using BillboardFramework;

// Initialize the engine
var engine = new IntrospectionEngine(name: "Custom Billboard Name");  // Name is optional

// Create a billboard
var billboard = new Billboard(engine);

// Display prompts and process responses
billboard.Display();

// Save logs
engine.SaveLogs(fileName: "custom_logs.json");  // Filename is optional
```

## Key Features

1. **Prompt Generation:**
   - Both versions include ethical alignment, goal evaluation, and user-centric prompts.

2. **Scoring Mechanism:**
   - Generates confidence and ethical alignment scores.

3. **Logging:**
   - Saves introspection logs for future analysis.

4. **Modularity:**
   - Clean separation of components: IntrospectionEngine, Billboard, and main execution.

## Extending the Framework

You can extend the framework by:
1. Adding more introspection prompts
2. Implementing custom scoring algorithms
3. Integrating with larger AI systems
4. Adding visualization for introspection results

## Version Control

### Git Push Task

The repository includes a Git Push task script that automates the process of initializing a Git repository, adding files, committing changes, and pushing to a remote repository.

#### Basic Usage

```bash
# Basic usage (commit with timestamp, no remote push)
python git_push_task.py

# Push to a remote repository
python git_push_task.py --remote "https://github.com/username/Billboard_Framework.git"

# With custom commit message
python git_push_task.py --message "Your commit message here"
```

For Windows users, a batch file is provided for easier execution:

```bash
# Basic usage
git_push.bat

# With options
git_push.bat --remote "https://github.com/username/Billboard_Framework.git" --message "Your commit message"
```

For more detailed information, see [GIT_PUSH_TASK_README.md](GIT_PUSH_TASK_README.md).

## License

This project is open source and available under the MIT License.
