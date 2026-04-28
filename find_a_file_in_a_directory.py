import os
import time

def find_file(filename: str, root: str = "C:\\", case_sensitive: bool = False) -> list[str]:
    """
    Search for a file by name on the entire drive.
    Returns a list of full paths where the file was found.
    """
    matches = []
    target = filename if case_sensitive else filename.lower()
    start_time = time.time()

    print(f"Searching for '{filename}' starting from {root}...")
    for dirpath, dirnames, filenames in os.walk(root, topdown=True, onerror=None):
        for file in filenames:
            check = file if case_sensitive else file.lower()
            if check == target:
                full_path = os.path.join(dirpath, file)
                matches.append(full_path)
                print(f"Found: {full_path}")
    elapsed = time.time() - start_time
    print(f"Search completed in {elapsed:.2f} seconds. Found {len(matches)} matches.")
    return matches

# usage
if __name__ == "__main__":
    results = find_file("xxx.xlsx")  # Change to your filename
    if results:
        print("\nAll matches:", results)
