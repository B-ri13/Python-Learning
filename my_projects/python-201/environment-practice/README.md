# Environment Variables Practice

This project demonstrates how to create a Python virtual
environment and configure custom environment variables.

## Create the virtual environment

```bash
python -m venv venv
```

## Activation Script

The following practice variables were added to the
bottom of venv/bin/activate:

```bash
export ENVIRONMENT="development"
export SECRET="i ate your sweets"
```

## Activate the environment

```bash
source venv/bin/activate
```

## Results

Successfully accessed the environment variables using
Python's os.getenv() function.

Expected output:

```text
Environment: development
Secret: i ate your sweets
```

## Concepts Practiced

- Virtual environments
- Bash export and unset commands
- Environment variables
- Python os module

The virtual environment is excluded from GitHub
using .gitignore.