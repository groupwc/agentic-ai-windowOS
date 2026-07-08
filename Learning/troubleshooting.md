# Troubleshooting (ปัญหาที่พบบ่อย)

## 1. ปัญหาการเชื่อมต่อ NotebookLM ผ่าน venv (PowerShell)
- **อาการ**: พิมพ์ `scripts\venv\Scripts\Activate.ps1` แล้วขึ้น Error ว่า `The module 'scripts' could not be loaded.` หรือ `The term is not recognized`
- **สาเหตุ**: PowerShell ต้องการให้ใส่ `.\` นำหน้าเมื่อต้องการรันสคริปต์ในโฟลเดอร์ปัจจุบัน (Relative path) และในบางครั้ง Terminal อาจจะไม่ได้เปิดอยู่ในโฟลเดอร์ของโปรเจกต์
- **วิธีแก้ที่ 1 (รันตามสเต็ปที่ถูกต้อง)**:
  ```powershell
  cd C:\Users\PC\OneDrive\groupwc\Desktop\agentic-ai
  .\scripts\venv\Scripts\Activate.ps1
  notebooklm login
  ```
- **วิธีแก้ที่ 2 (ทางลัด - รันผ่าน Full Path โดยไม่ต้อง Activate venv)**:
  ```powershell
  C:\Users\PC\OneDrive\groupwc\Desktop\agentic-ai\scripts\venv\Scripts\notebooklm.exe login
  ```

## 2. ปัญหาเซสชันหมดอายุ (Authentication expired or invalid)
- **อาการ**: ระบบฟ้องว่า `Unexpected error: Authentication expired or invalid.` และดึงข้อมูลไม่ได้
- **สาเหตุ**: เซสชันการล็อกอินของ Google หมดอายุตามระยะเวลาความปลอดภัย
- **วิธีแก้**: ต้องทำการล็อกอินใหม่เพื่ออัปเดตเซสชัน โดยรันคำสั่ง:
  ```powershell
  C:\Users\PC\OneDrive\groupwc\Desktop\agentic-ai\scripts\venv\Scripts\notebooklm.exe login
  ```
  จากนั้นระบบจะเปิดหน้าต่างเบราว์เซอร์ให้กดยืนยันตัวตนกับ Google อีกครั้ง
