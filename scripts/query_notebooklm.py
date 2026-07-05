#!/usr/bin/env python3
"""
query_notebooklm.py
สะพานเชื่อมระหว่าง researcher agent และ NotebookLM
ใช้งาน: python3 query_notebooklm.py "<notebook_id>" "<คำถาม>"
"""

import sys
import subprocess
import json

VENV_NOTEBOOKLM = "/Users/groupwc/Desktop/Agentic AI/scripts/venv/bin/notebooklm"


def list_notebooks():
    """แสดงรายการ notebook ทั้งหมด"""
    result = subprocess.run(
        [VENV_NOTEBOOKLM, "list", "--json"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"ERROR: {result.stderr}", file=sys.stderr)
        sys.exit(1)

    data = json.loads(result.stdout)
    for nb in data["notebooks"]:
        print(f"{nb['id'][:6]}  {nb['title']}")


def ask_notebook(notebook_id: str, question: str):
    """ถามคำถามกับ notebook ที่ระบุ (รองรับ partial ID)"""
    # set notebook context ก่อน
    use_result = subprocess.run(
        [VENV_NOTEBOOKLM, "use", notebook_id],
        capture_output=True, text=True
    )
    if use_result.returncode != 0:
        print(f"ERROR: ไม่พบ notebook ID '{notebook_id}'", file=sys.stderr)
        print(f"ใช้คำสั่ง: python3 query_notebooklm.py list  เพื่อดูรายการ notebook", file=sys.stderr)
        sys.exit(1)

    # ถามคำถาม
    ask_result = subprocess.run(
        [VENV_NOTEBOOKLM, "ask", question],
        capture_output=True, text=True
    )
    if ask_result.returncode != 0:
        print(f"ERROR: {ask_result.stderr}", file=sys.stderr)
        sys.exit(1)

    # ดึงเฉพาะส่วน Answer ออกมา ตัด UI output ของ CLI ทิ้ง
    output = ask_result.stdout
    if "Answer:" in output:
        answer_start = output.index("Answer:") + len("Answer:")
        print(output[answer_start:].strip())
    else:
        print(output)


def main():
    if len(sys.argv) < 2:
        print("วิธีใช้:")
        print("  python3 query_notebooklm.py list")
        print("  python3 query_notebooklm.py <notebook_id> \"<คำถาม>\"")
        sys.exit(1)

    command = sys.argv[1]

    if command == "list":
        list_notebooks()
    else:
        # sys.argv[1] = notebook_id, sys.argv[2] = question
        if len(sys.argv) < 3:
            print("ERROR: ต้องระบุคำถามด้วย", file=sys.stderr)
            print("ตัวอย่าง: python3 query_notebooklm.py abc123 \"IELTS Writing Task 2 structure\"", file=sys.stderr)
            sys.exit(1)
        notebook_id = sys.argv[1]
        question = sys.argv[2]
        ask_notebook(notebook_id, question)


if __name__ == "__main__":
    main()
