# File Read & Write Challenge 🖋️
# This program asks for a file name, reads it,
# and writes the content in uppercase to a new file.

filename = input("Enter the filename: ")

try:
    # Try to open and read the file
    file = open(filename, "r")
    content = file.read()
    file.close()

    # Modify the content (make it uppercase)
    new_content = content.upper()

    # Write to a new file
    new_filename = "modified_" + filename
    new_file = open(new_filename, "w")
    new_file.write(new_content)
    new_file.close()

    print("File has been saved as", new_filename)

except FileNotFoundError:
    print("Error: File not found!")
except:
    print("Something went wrong while reading file.")
