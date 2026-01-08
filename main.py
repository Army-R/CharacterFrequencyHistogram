# Iport the strerror module
from os import strerror

# Ask the user for the file's name
file_name = input("Enter the file name: ")

try:
    # Read the file
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read().lower() # Convert content to lowercase
        
        # Create a dictionary to store the counts
        letter_counts = {}
        
        # Count all the latin letters
        for letters in content:
            if letters.isalpha() and letters.isascii():
                letter_counts[letters] = letter_counts.get(letters, 0) + 1
        
        # Print the counts sorted by alphabetical order
        for letter in sorted(letter_counts.keys()):
            print(f"{letter} -> {letter_counts[letter]}")
        
except IOError as e:
    if e.errno is not None:
        print("Cannot read the file: ", strerror(e.errno))