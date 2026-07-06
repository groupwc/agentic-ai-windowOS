import os
import glob

files = [
    r"C:\Users\PC\OneDrive\groupwc\Desktop\agentic-ai\Learning\.gemini\agents\researcher.md",
    r"C:\Users\PC\OneDrive\groupwc\Desktop\agentic-ai\content\.gemini\agents\researcher.md",
    r"C:\Users\PC\OneDrive\groupwc\Desktop\agentic-ai\english-course\.gemini\agents\researcher.md",
    r"C:\Users\PC\OneDrive\groupwc\Desktop\agentic-ai\english-course\.gemini\skills\exam-formatter.md",
    r"C:\Users\PC\OneDrive\groupwc\Desktop\agentic-ai\scripts\query_notebooklm.py"
]

mac_path = "/Users/groupwc/Desktop/Agentic AI/"
win_path = "C:/Users/PC/OneDrive/groupwc/Desktop/agentic-ai/"

for filepath in files:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        new_content = content.replace(mac_path, win_path)
        new_content = new_content.replace("venv/bin/notebooklm", "venv/Scripts/notebooklm.exe")
        new_content = new_content.replace("venv/bin/python3", "venv/Scripts/python.exe")
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated paths in {filepath}")
    except Exception as e:
        print(f"Error processing {filepath}: {e}")
