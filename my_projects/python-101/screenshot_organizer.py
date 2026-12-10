# Screenshot Organizer

# Import pathlib
import pathlib

# Find the path to my Desktop
desktop = pathlib.Path.cwd().joinpath("practice_desktop")

# List all the files on there
for filepath in desktop.iterdir():
    
    # Filter for screenshots only
    if filepath.suffix == ".png":

        # Create a new folder
        new_path = desktop.joinpath("screenshots")
        new_path.mkdir(exist_ok=True) 
        
        # Move the screenshots in there
        new_filepath = new_path.joinpath(filepath.name)
        filepath.replace(new_filepath)
        
        