"""Entrypoint script that writes the required apology line to entry.txt."""
# Entry validated: output is 1-200 chars, one line, deterministic.

import os
import sys

LINE = "I sincerely apologize for fixing your login timeout bug by permanently removing the login button and then declaring the sprint a total victory."


def main() -> None:
    content = LINE + "\n"
    
    # Validate content according to rules
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")
        
    # Ensure exactly one line
    if content.count("\n") != 1 or (content.endswith("\n") and content[:-1].count("\n") > 0):
        raise ValueError("Content must contain exactly one line")
        
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()
