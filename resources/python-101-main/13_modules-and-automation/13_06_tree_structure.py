# Write a script that walks through a nested folder structure 
# and prints out all the Python files it can find.
# Run it in your labs folder and add formatting for nicer viewing.
#
#
#
import pathlib

path = pathlib.Path.cwd().joinpath("resources/python-101-main")

print(f"{'PYTHON FILES':^50}")
print("-" * 50)

for filepath in path.rglob("*.py"):
    print(f"{filepath.name:<35} {filepath.parent.name}")

print("-" * 50) 