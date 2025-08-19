# File Read & Write Challenge + Error Handling Lab

def main():
    # Ask user for input file name
    filename = input("Enter the filename to read: ")

    try:
        # Try opening the file
        with open(filename, "r") as f:
            content = f.read()

        # Process the content (example: make uppercase)
        modified_content = content.upper()

        # Define output file
        output_file = "modified_" + filename

        # Write the modified content to new file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"Success! Modified file saved as '{output_file}'")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
