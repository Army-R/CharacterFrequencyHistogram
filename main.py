# Iport the strerror module
from os import strerror

# Ask the user for the file's name
file_name = input("Enter the file name to analyze: ")

try:
    # Read the file
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read().lower() # Convert text to lowercase
        
        # Create a dictionary to store the counts
        letter_counts = {}
        
        # Count all the latin letters
        for letters in content:
            if letters.isalpha() and letters.isascii():
                letter_counts[letters] = letter_counts.get(letters, 0) + 1
        
        #Write the results to an output file
        with open(file_name.replace(".txt", ".hist"), "w", encoding="utf-8") as output_file:
            # Sorted the result by letter's frequency
            for letter in sorted(letter_counts, key=lambda x: letter_counts[x], reverse=True):
                result = f"{letter} -> {letter_counts[letter]}\n"
                output_file.write(result)
            
except IOError as e:
    if e.errno is not None:
        print("IOError: ", strerror(e.errno))

else:
    print("Your file is ready for review.") 

