---
name: meeting-pipeline
description: สรุปรายงานการประชุมแบบ pipeline — คัดกรอง → วิเคราะห์ → วางแผน ทีละคน ส่ง output ต่อกัน บันทึกลง local และ Google Drive
---

## When to use

- User ส่ง path ไฟล์รายงานประชุม และต้องการ summary, มติ, และ action plan แบบที่แต่ละส่วน cross-reference กัน
- `/meeting-pipeline <path>`

## Steps

1. ถามหา path ไฟล์รายงานถ้าไม่ได้รับมา

2. **แปลงไฟล์ input ถ้าเป็น .doc หรือ .docx** — ตรวจสอบ OS ก่อนด้วย `uname -s`:
   - ถ้าได้ `Darwin` → Mac
   - ถ้า command ไม่ทำงาน หรือได้ผลอื่น → Windows

   **Mac:**
   ```bash
   textutil -convert txt "<PATH_ไฟล์ประชุม>" -output "/tmp/meeting_temp_input.txt"
   ```
   แล้วใช้ path `/tmp/meeting_temp_input.txt` แทน path เดิมในขั้นตอนถัดไป

   **Windows:**
   ```powershell
   $inputPath = "<PATH_ไฟล์ประชุม>"
   $w = New-Object -ComObject Word.Application; $w.Visible = $false
   $d = $w.Documents.Open($inputPath)
   $text = $d.Content.Text
   $d.Close($false); $w.Quit()
   $text | Out-File "$env:TEMP\meeting_temp_input.txt" -Encoding utf8
   ```
   แล้วใช้ path `$env:TEMP\meeting_temp_input.txt` แทน path เดิมในขั้นตอนถัดไป

   ถ้าไฟล์เป็น .md หรือ .txt ข้ามขั้นตอนนี้ได้เลย

3. Dispatch **ผู้ควบคุม-ประชุม** ตัวเดียว โดยส่ง path ไฟล์เข้าไปใน prompt

4. รอผลจากผู้ควบคุม-ประชุม

5. แสดง report ที่ได้รับกลับมาใน chat

6. **บันทึก HTML ลง local** — แปลง output ของ orchestrator เป็น HTML ตาม template ด้านล่าง แล้วบันทึกไฟล์ไว้ที่:
   `reports/<ชื่อไฟล์ input ไม่มี extension>_สรุป.html`

   ไฟล์นี้เปิดได้ทั้ง Word และ Google Docs โดยตรง และใช้ได้แม้ไม่มี internet

7. **อัปโหลด HTML ไปยัง Google Drive** — ใช้ HTML เดียวกันกับข้อ 6 เรียก `mcp__gemini_ai_Google_Drive__create_file` ด้วย:
   - `title`: `<ชื่อไฟล์ input ไม่มี extension>_สรุป`
   - `textContent`: HTML ที่สร้างจาก template
   - `contentMimeType`: `text/html`

   ถ้า Google Drive upload ล้มเหลว ให้แจ้ง user และข้ามขั้นตอนนี้ — ไฟล์ local ยังคงอยู่

8. แจ้งผลให้ user ทราบทั้งสองช่องทาง:
   - **Local:** path ของไฟล์ใน `reports/`
   - **Google Drive:** URL รูปแบบ `https://drive.google.com/file/d/<id>/view` พร้อมแนะนำให้คลิก **"Open with Google Docs"**

   จากนั้นลบ temp file ตาม OS:

   **Mac:** `rm -f /tmp/meeting_temp_input.txt`

   **Windows:** `Remove-Item "$env:TEMP\meeting_temp_input.txt" -ErrorAction SilentlyContinue`

---

## HTML Template

สร้าง HTML จาก output ของ orchestrator โดยใส่ข้อมูลจริงในทุก placeholder `{...}`:

```html
<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"></head>
<body>

<h1>รายงานสรุปการประชุม</h1>
<p><strong>ชื่อการประชุม:</strong> {ชื่อการประชุม}</p>
<p><strong>วันที่:</strong> {วันที่ประชุม}</p>
<p><strong>สถานที่:</strong> {สถานที่ (ถ้าระบุ)}</p>
<p><strong>ประธาน:</strong> {ชื่อประธาน}</p>

<hr>
<h2>ผู้เข้าร่วมประชุม</h2>

<table border="1" cellpadding="8" cellspacing="0" style="border-collapse:collapse;width:100%">
  <thead>
    <tr style="background-color:#f0f0f0">
      <th>ชื่อ-นามสกุล</th>
      <th>ตำแหน่ง / หน่วยงาน</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>{ชื่อ}</td>
      <td>{ตำแหน่ง/หน่วยงาน}</td>
    </tr>
    {แถวอื่นๆ ทำซ้ำ}
  </tbody>
</table>

<p><strong>ผู้ไม่ได้เข้าร่วม / ผู้แทน:</strong> {ถ้ามี ระบุชื่อและเหตุผล — ถ้าไม่มีให้ตัดบรรทัดนี้ออก}</p>

<hr>
<h2>ส่วนที่ 1 — ข้อมูลตามวาระ</h2>

<h3>{หัวข้อวาระที่ 1}</h3>
<ul>
  <li>{ประเด็น / ผู้พูด}</li>
  <li>...</li>
</ul>
<p><strong>มติ:</strong> {มติของวาระนี้ ถ้ามี}</p>

{วาระอื่นๆ ทำซ้ำในรูปแบบเดียวกัน}

<hr>
<h2>ส่วนที่ 2 — มติและ Key Insights</h2>

<h3>มติที่ประชุม</h3>
<ul>
  <li><strong>มติ {ลำดับ}:</strong> {เนื้อหามติ}</li>
  <li>...</li>
</ul>

<h3>Key Insights</h3>
<ul>
  <li>{insight แต่ละข้อ}</li>
  <li>...</li>
</ul>

<h3>ประเด็นที่ยังไม่ได้ข้อสรุป</h3>
<ul>
  <li>{ประเด็น หรือ "none"}</li>
</ul>

<hr>
<h2>ส่วนที่ 3 — Action Plan</h2>

<h3>รายการมอบหมายงาน</h3>

<table border="1" cellpadding="8" cellspacing="0" style="border-collapse:collapse;width:100%">
  <thead>
    <tr style="background-color:#f0f0f0">
      <th>ผู้รับผิดชอบ</th>
      <th>งาน</th>
      <th>สถานะ</th>
      <th>กำหนด</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>{ผู้รับผิดชอบ}</td>
      <td>{งานที่ต้องทำ}</td>
      <td>{แล้วเสร็จ / กำลังดำเนิน / ขอขยายเวลา / ขอชะลอ / ติดขัด}</td>
      <td>{deadline หรือ "ไม่ระบุ"}</td>
    </tr>
    {แถวอื่นๆ ทำซ้ำ}
  </tbody>
</table>

<h3>ประเด็นที่ต้องติดตาม</h3>
<ul>
  <li><strong>[รอตัดสินใจ]</strong> {ประเด็นที่รอการตัดสินใจหรือมติเพิ่มเติม}</li>
  <li><strong>[ความเสี่ยง]</strong> {ประเด็นที่อาจกระทบ action plan หรือการดำเนินการ}</li>
  <li>...</li>
</ul>

</body>
</html>
```

---

## หมายเหตุ

การ dispatch worker ทีละคนเป็น pipeline เป็นหน้าที่ของ ผู้ควบคุม-ประชุม ทั้งหมด — skill ไม่ต้องจัดการเอง
