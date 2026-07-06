import os

directory = r"C:\Users\PC\OneDrive\groupwc\Desktop\agentic-ai"

# First, rename files and folders
# We do this bottom-up to avoid issues with changed parent directory names
for root, dirs, files in os.walk(directory, topdown=False):
    for name in files:
        if name == "AGENTS.md":
            old_path = os.path.join(root, name)
            new_path = os.path.join(root, "AGENTS.md")
            os.rename(old_path, new_path)
            print(f"Renamed {old_path} to {new_path}")
        
    for name in dirs:
        if name == ".gemini":
            old_path = os.path.join(root, name)
            new_path = os.path.join(root, ".gemini")
            os.rename(old_path, new_path)
            print(f"Renamed {old_path} to {new_path}")

# Now replace text in all files
for root, dirs, files in os.walk(directory):
    if ".git" in root: continue
    for name in files:
        filepath = os.path.join(root, name)
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Text replacements
            new_content = content.replace("AGENTS.md", "AGENTS.md")
            new_content = new_content.replace(".gemini", ".gemini")
            new_content = new_content.replace("Antigravity", "Antigravity")
            new_content = new_content.replace("Antigravity", "Antigravity")
            new_content = new_content.replace("Gemini", "Gemini")
            new_content = new_content.replace("gemini", "gemini")
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Updated content in {filepath}")
        except Exception as e:
            # Maybe it's a binary file or unreadable, ignore
            pass
