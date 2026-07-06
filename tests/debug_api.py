import os
from dotenv import load_dotenv, find_dotenv

def main():
    # Find the .env file path
    dotenv_path = find_dotenv()
    # Load the .env file
    load_dotenv(dotenv_path)
    
    # Read GEMINI_API_KEY
    api_key = os.getenv("GEMINI_API_KEY")
    
    # Print current working directory and .env path
    print(f"Current Working Directory: {os.getcwd()}")
    print(f"Loaded .env Path: {os.path.abspath(dotenv_path) if dotenv_path else 'Not found'}")
    
    # Print whether the key exists
    if api_key is not None:
        print("GEMINI_API_KEY exists: True")
        # Print the first 6 characters of the key followed by ... (never print the full key)
        masked_key = api_key[:6] + "..."
        print(f"First 6 characters: {masked_key}")
        # Print the total length of the key
        print(f"Total length: {len(api_key)}")
    else:
        print("GEMINI_API_KEY exists: False")

if __name__ == "__main__":
    main()
