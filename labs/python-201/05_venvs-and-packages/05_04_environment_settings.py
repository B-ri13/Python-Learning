# Create a virtual environment and edit the activation script to add
# the following information:
# 
# - ENVIRONMENT="development"
# - SECRET="i ate your sweets"
# 
# Then write the necessary code to access and print the values of these
# two environment variables in this script.
#
#
#

# Environment Variables Practice
# Access environment variables using the os module

import os


# Get the environment variables
environment: str | None = os.getenv("ENVIRONMENT")
secret: str | None = os.getenv("SECRET")


# Display the environment variables
print(f"Environment: {environment}")
print(f"Secret: {secret}")
