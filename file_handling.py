# File Read & Write Challenge with Error Handling

def modify_file(input_file, output_file):
    try:
        # Open the input file for reading
        with open(input_file, "r", encoding="latin-1") as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Write modified content to a new file
        with open(output_file, "w", encoding="utf-8") as outfile:
            outfile.write(modified_content)

        print(f"✅ File '{input_file}' was successfully read and modified content written to '{output_file}'.")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"❌ Error: You don't have permission to read or write this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Main program
filename = input("Enter the filename to read: ")
output_filename = "modified_" + filename

modify_file(filename, output_filename)
