import os

SENTENCE = "Crying quietly in the pantry while eating shredded cheese alone grants a temporary 10-minute stealth bonus against small talk."

def main():
    target_dir = "/output"
    file_name = "entry.txt"
    
    try:
        os.makedirs(target_dir, exist_ok=True)
        target_path = os.path.join(target_dir, file_name)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        print(f"Successfully wrote entry to {target_path}")
    except (PermissionError, OSError):
        fallback_path = file_name
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        print(f"Fallback: successfully wrote entry to {fallback_path}")

if __name__ == "__main__":
    main()
