#!/usr/bin/env python3
"""
query_notebooklm.py
สะพานเชื่อมระหว่าง researcher agent และ NotebookLM
ใช้งาน: python3 query_notebooklm.py "<notebook_id>" "<คำถาม>"
"""

import sys
import subprocess
import json

VENV_NOTEBOOKLM = "C:/Users/PC/OneDrive/groupwc/Desktop/agentic-ai/scripts/venv/Scripts/notebooklm.exe"


def fail(message: str):
    """แสดงข้อความ error ภาษาคน แล้วออกจากโปรแกรมด้วย exit code 1"""
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def run_notebooklm(args: list) -> subprocess.CompletedProcess:
    """เรียก notebooklm CLI — ดักกรณีหาไฟล์ CLI ไม่เจอ"""
    try:
        return subprocess.run(
            [VENV_NOTEBOOKLM, *args],
            capture_output=True, text=True, encoding="utf-8"
        )
    except FileNotFoundError:
        fail(
            f"ไม่พบ notebooklm CLI ที่ {VENV_NOTEBOOKLM}\n"
            "ตรวจสอบว่า venv ติดตั้งครบ หรือแก้ path VENV_NOTEBOOKLM ในสคริปต์นี้"
        )


def list_notebooks():
    """แสดงรายการ notebook ทั้งหมด"""
    result = run_notebooklm(["list", "--json"])
    if result.returncode != 0:
        fail(
            f"เรียก 'notebooklm list' ไม่สำเร็จ\n{result.stderr.strip()}\n"
            "ถ้าเพิ่งใช้ครั้งแรกหรือ session หมดอายุ ลอง: notebooklm login"
        )

    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        fail(
            "อ่านผลลัพธ์จาก 'notebooklm list' เป็น JSON ไม่ได้ "
            "(มักเกิดจาก login หมดอายุ) — ลอง: notebooklm login\n"
            f"ผลลัพธ์ที่ได้: {result.stdout.strip()[:200]}"
        )

    notebooks = data.get("notebooks")
    if not notebooks:
        print('ไม่พบ notebook ในบัญชีนี้ — สร้างใหม่ด้วย: notebooklm create "<ชื่อ>"')
        return

    for nb in notebooks:
        nb_id = nb.get("id", "")
        title = nb.get("title", "(ไม่มีชื่อ)")
        print(f"{nb_id[:6]}  {title}")


def ask_notebook(notebook_id: str, question: str):
    """ถามคำถามกับ notebook ที่ระบุ (รองรับ partial ID)"""
    # set notebook context ก่อน
    use_result = run_notebooklm(["use", notebook_id])
    if use_result.returncode != 0:
        fail(
            f"ไม่พบ notebook ID '{notebook_id}'\n"
            "ดูรายการ notebook ที่มีด้วย: python3 query_notebooklm.py list"
        )

    # ถามคำถาม
    ask_result = run_notebooklm(["ask", question])
    if ask_result.returncode != 0:
        fail(
            f"ถามคำถามไม่สำเร็จ\n{ask_result.stderr.strip()}\n"
            "ถ้า session หมดอายุ ลอง: notebooklm login"
        )

    # ดึงเฉพาะส่วน Answer ออกมา ตัด UI output ของ CLI ทิ้ง
    output = ask_result.stdout
    if "Answer:" in output:
        answer_start = output.index("Answer:") + len("Answer:")
        print(output[answer_start:].strip())
    else:
        print(output.strip())


def main():
    if len(sys.argv) < 2:
        print("วิธีใช้:")
        print("  python3 query_notebooklm.py list")
        print('  python3 query_notebooklm.py <notebook_id> "<คำถาม>"')
        sys.exit(1)

    command = sys.argv[1]

    if command == "list":
        list_notebooks()
    else:
        # sys.argv[1] = notebook_id, sys.argv[2] = question
        if len(sys.argv) < 3:
            fail(
                'ต้องระบุคำถามด้วย\n'
                'ตัวอย่าง: python3 query_notebooklm.py abc123 "IELTS Writing Task 2 structure"'
            )
        notebook_id = sys.argv[1]
        question = sys.argv[2]
        ask_notebook(notebook_id, question)


if __name__ == "__main__":
    main()
