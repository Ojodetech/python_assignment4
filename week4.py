# File Read & Write Challenge + Error Handling Lab

def main():
    # Ask user for filename
    filename = input("Enter the name of the file to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content (example: make all text uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as f:
            f.write(modified_content)

        print(f"Modified content written to {new_filename}")

    except FileNotFoundError:
        print("Error: The file you entered does not exist ❌")
    except PermissionError:
        print("Error: You don’t have permission to read this file 🔒")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
