import os
from pathlib import Path

# Create the folder if it doesn't exist
folder_path = Path('C:/testfolder')
folder_path.mkdir(parents=True, exist_ok=True)

# Ask the user for input
user_text = input("Enter the text you want to save: ")

# Create the full file path inside the folder
file_path = folder_path / 'testtext.txt'

# Write the input to the file
file_path.write_text(user_text)

# Confirm by reading it back
print("Saved text:")
print(file_path.read_text())