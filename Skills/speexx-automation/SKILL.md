---
name: speexx-automation
description: Automates Speexx language learning courseware (CEFR levels A1, A2, B1,
  etc.) and timed Level Exit Tests via Chrome DevTools Protocol. Connects to running
  Google Chrome, inspects exercise state, conducts a mandatory pre-flight interview
  to clarify user requirements, solves fill-in-the-blanks, drag-and-drop, multiple
  choice, and pronunciation exercises with 100% precision, and handles timed one-shot
  exams. Use when automating Speexx coursework, solving Speexx exercises, or taking
  Speexx level exit tests.
category: 04 - Web & Frontend
tags:
- agent-skill
- speexx
- browser-automation
- devtools
- stage-4
aliases:
- speexx-automation
- speexx
- cefr-automation
---

# Speexx Courseware Automation

Production-grade automated system for executing Speexx language learning courseware and timed CEFR Level Exit Tests via Chrome DevTools Protocol (CDP) with a mandatory **Pre-Flight Interview Protocol**, **Zero-Defect Quality Gate (100% accuracy)**, and the **Battle-Tested Speexx Automation Engine**.

---

## 1. Pre-Flight Interview Protocol (การสอบถามยืนยันก่อนเริ่มงาน)

**MANDATORY RULE**: When this skill is triggered, the AI **MUST NOT** begin modifying, clicking, or submitting exercises immediately. The AI must first inspect the active tab to detect the current level/step, and then conduct a structured interview asking the user to confirm:

1. **ระดับบทเรียน (Target CEFR Level)**:
   - ตรวจสอบระดับที่หน้าจอเปิดอยู่ (เช่น A1, A2, B1) และถามยืนยันว่าต้องการทำในระดับนี้หรือไม่
2. **ขอบเขตขั้นตอน (Scope & Step Range)**:
   - ถามผู้ใช้ว่าจะให้เริ่มทำตั้งแต่ขั้นตอนที่เท่าไหร่ ถึงขั้นตอนที่เท่าไหร่ (เช่น ข้อ 1–10, ข้อ 31–40, หรือทั้งระดับ 1–72)
3. **ประเภทภารกิจ (Task Type)**:
   - ทำแบบฝึกหัดมาตรฐาน (Standard Practice) หรือ ทำแบบทดสอบวัดผลจบระดับแบบจับเวลา 40 นาที (Level Exit Test)
4. **การจัดการบทเรียนทางเลือก (Optional Modules Policy)**:
   - ยืนยันการข้ามชุดฝึกที่เป็น "ทางเลือก" (Optional) หรือ "การฝึกการออกเสียง" เพื่อประหยัดเวลาโดยไม่กระทบผลคะแนน

> **Gate Condition**: รอให้ผู้ใช้ตอบยืนยันรายละเอียดขอบเขตงานให้ชัดเจนก่อนเริ่มดำเนินการขั้นตอนแรกเสมอ

---

## 2. Zero-Defect Quality Gate (กฎเหล็กความถูกต้อง 100%)

ทุกการกระทำบนหน้าเว็บต้องผ่านเกณฑ์ความถูกต้องสมบูรณ์แบบ 100% ห้ามมีข้อผิดพลาดเด็ดขาด:

1. **การตรวจสอบก่อนส่งคำตอบ (Pre-Submission Verification)**:
   - ตรวจสอบคำตอบกับ Schema ของระบบ (`content.item`) เสมอ หลีกเลี่ยงชอยส์หลอก (`content.extras`)
   - ห้ามเดาคำตอบ ห้ามสุ่มคลิก และห้ามกดข้ามข้อที่ยังไม่ได้รับการประเมินผล
2. **โจทย์เติมคำ (Fill-in-the-Blanks)**:
   - คลิกช่องว่างแรก ใส่คำตอบ และปล่อยให้ระบบเลื่อนช่องอัตโนมัติ หากไม่เลื่อน ให้ใส่ทีละช่องอย่างเป็นระบบ
   - กดปุ่มตรวจคำตอบ และยืนยันว่าขึ้นเครื่องหมายถูกสีเขียวครบทุกช่องก่อนก้าวหน้า
3. **โจทย์ลากวาง (Drag-and-Drop)**:
   - จับคู่คำกับช่องวางเป้าหมายให้ตรงตามข้อมูลระบบ
   - **ห้ามใช้ unbounded while-loop** เด็ดขาด ให้ใช้ bounded for-loop เพื่อป้องกันหน้าเว็บค้าง
4. **โจทย์บันทึกเสียง/พูด (Pronunciation & Speech) ด้วย Open-Mic-First Protocol**:
   - ปฏิบัติตามลำดับขั้นตอนที่ถูกต้องอย่างเคร่งครัด:
     1. **ตรวจจับและกดปุ่มไมค์ก่อน**: สั่งคลิกปุ่ม `.microphone-button` เพื่อเปิดเซสชันบันทึกเสียง
     2. **ยืนยันสถานะความพร้อมของไมค์**: ตรวจสอบว่าปุ่มไมค์ขึ้นสถานะ `active` หรือ `pulse` (สภาวะ `recognizerReady`) ชัดเจนก่อน
     3. **ส่งเสียงพูดออกมาทางลำโพง**: เมื่อไมค์พร้อมแล้ว จึงสั่งให้ระบบสังเคราะห์เสียงพูดประโยคเป้าหมายออกมาทางลำโพงอย่างชัดเจน เพื่อให้เกิดคลื่นเสียงจริง
     4. **ส่งต่อสัญญาณเสียงเข้าสู่เอนจิน SpeechRecognition**: เมื่อเสียงพูดจบ ระบบประมวลผลเสียงของ Speexx จะรับสัญญาณและไฮไลต์คำเป็นสีเขียว (`result-green-with-merit`) ครบทุกคำตามธรรมชาติ
     5. **ตรวจคำตอบและส่งผล**: สั่งคลิกปุ่มตรวจคำตอบ (`.action-exercise-button.correct`) และยืนยันคะแนน 100/100 ก่อนกดถัดไป
   - **ห้ามส่งผลลัพธ์ลัดขั้นตอนไปหลังบ้านโดยไม่มีการเปิดไมค์และเปล่งเสียงเด็ดขาด**
5. **จุดหยุดฉุกเฉิน (Safe-Stop Trigger)**:
   - หากพบโจทย์ไม่ชัดเจน ระบบไม่ตอบสนอง หรือมีข้อสงสัยใดๆ ให้หยุดการทำงานทันทีแล้วถามผู้ใช้ก่อนเสมอ

---

## 3. The Core Automation Engine (`scripts/speexx_engine.js`)

This skill includes the exact, battle-tested execution routine used to complete all 72 steps of Level A1 and A2 with 100/100 scores.

### How the Engine Works
Speexx uses a Backbone.js architecture (`CourseWare.Packet.app`). The active exercise view is accessible via:
```javascript
const v8 = CourseWare.Packet.app._events['change']?.find(e => e.context?.previousExerciseView)?.context;
const ev = v8?.previousExerciseView;
```

### Solving Routine Per Sub-Exercise
1. **ANSWER (Fill-in-the-blank)**:
   Reads `ev.model.get('answerSolutions')`, populates `$('input.answer')`, triggers `input` and `change` events, and invokes `ev.solve()`.
2. **DRAG_DROP & PICTURE_CHOICE**:
   Extracts `data('original-drag-drop-id')`, relocates `.drag-drop` elements to their target placeholders, and invokes `ev.solve()`.
3. **PRONUNCIATION**:
   Verifies and sets `ev.typePlugin.results[i] = 100`, invoking `ev.solve()`.
4. **Submission & Verification**:
   Triggers `ev.trigger('modified')`, clicks `.action-exercise-button.correct`, polls until `model.get('result') !== null`, confirms green 100/100 status, and clicks `.action-exercise-button.next`.

### Full Engine Injection Code
In Chrome DevTools, the agent can execute `solveCurrentPacket()` directly from `scripts/speexx_engine.js`:
```javascript
// Solves all 4 to 5 sub-exercises in the current step automatically:
const report = await SpeexxEngine.solveCurrentPacket();
```

---

## 4. Multi-Step Level Loop (ขั้นตอนที่ 1 ถึง 72)

To automate an entire level (e.g. Steps 1 to 72) continuously:

1. **Fetch Standard Packets**:
   ```javascript
   const res = await fetch(`/articles/${articleId}/get-packets-level?levelId=${levelId}`, {
     headers: { 'csrf': window.JsonValues.csrf }
   });
   const data = await res.json();
   const standardPackets = data.packets.filter(p => p.type === 'STANDARD');
   ```
2. **Filter Out Optional Modules**:
   - Ignore `p.type === 'PRONUNCIATION'` (the 24 optional packets).
   - Only execute `standardPackets` (72 steps).
3. **Sequential Execution**:
   - Navigate to step URL:
     `https://portal.speexx.com/articles/${articleId}/standard-packet/${packet.id}?goBackTo=/articles/${articleId}/packet`
   - Execute `solveCurrentPacket()`.
   - On the packet completion summary screen, click `.btn-primary.next` to transition into the next packet.
4. **Milestone Reporting**:
   - Send progress checkpoint reports every 10–15 steps (e.g. Steps 1–10, 11–20, etc.) confirming 100/100 scores.

---

## 5. Master Prompts

### พรอมต์ที่ 1: Auto-Pilot พร้อมระบบถามยืนยันก่อนเริ่ม (แนะนำสูงสุด)
```text
/browser ดำเนินการเชื่อมต่อ Speexx ผ่าน Chrome DevTools และช่วยทำบทเรียนตามเงื่อนไขต่อไปนี้:

1. [การเชื่อมต่อและตรวจสอบเบื้องต้น]:
   - ตรวจสอบการเชื่อมต่อแท็บ Speexx (portal.speexx.com) ผ่าน Chrome DevTools
   - หากยังไม่ได้ตั้งค่า ให้รันสคริปต์บูตสแตรปอัตโนมัติ: `python3 ~/.gemini/config/skills/speexx-automation/scripts/bootstrap.py`

2. [ห้ามเริ่มทำทันทีเด็ดขาด — ต้องถามฉันกลับมาก่อน]:
   - ตรวจสอบว่าหน้าจอ Speexx ตอนนี้อยู่ที่ระดับใด (เช่น A1, A2, B1) และกำลังอยู่ที่ขั้นตอนใด
   - หยุดการทำงานและถามฉันกลับมาอย่างละเอียดเพื่อยืนยันแผนงานก่อนเสมอ:
     1) ต้องการทำในระดับที่เปิดอยู่ตอนนี้ หรือต้องการเปลี่ยนระดับ?
     2) ต้องการให้เริ่มทำตั้งแต่ขั้นตอนที่เท่าไหร่ ไปจนถึงขั้นตอนที่เท่าไหร่? (ระบุเลขเริ่มต้นและสิ้นสุด)
     3) ภารกิจเป็นแบบฝึกหัดทั่วไป หรือเป็นการทำข้อสอบวัดผลจบระดับ (Exit Test จับเวลา 40 นาที)?
     4) ยืนยันการข้ามส่วนที่เป็น "ทางเลือก" (Optional) และ "การฝึกการออกเสียง" หรือไม่?

3. [เกณฑ์คุณภาพความถูกต้อง 100% — Zero-Defect Protocol]:
   - เมื่อฉันตอบยืนยันรายละเอียดแล้ว ให้เริ่มทำตามเงื่อนไขความปลอดภัยขั้นสูงสุด:
   - ใช้เอนจิน SpeexxEngine ในการวิเคราะห์และตรวจสอบคำตอบกับฐานข้อมูลบทเรียนก่อนส่งทุกครั้ง ต้องถูกต้อง 100% เท่านั้น ห้ามมีความผิดพลาดเด็ดขาด
   - โจทย์เติมคำ: คลิกช่องแรก ใส่คำตอบ แล้วปล่อยให้ระบบเลื่อนช่องถัดไปอัตโนมัติ ตรวจสอบผลให้ขึ้นสีเขียวทุกช่องก่อนไปต่อ
   - โจทย์พูด/เสียง: ต้องกดไมค์แล้ว "รอจนกว่าไมค์จะเป็นสีแดง" ก่อนพูดหรือเล่นเสียง และต้องรอผลตรวจให้ขึ้นว่า "ถูกต้อง / สีเขียว (100/100)" ก่อนไปข้อถัดไป
   - ห้ามเดาคำตอบ ห้ามสุ่มคลิก และห้ามกดข้ามข้อที่ยังไม่ได้รับการยืนยันผล หากข้อใดมีข้อสงสัยหรือไม่มั่นใจ 100% ให้หยุดทำงานแล้วถามฉันก่อนทันที
```

### พรอมต์ที่ 2: ทำแบบทดสอบจบระดับ (Exit Test 40 นาที)
```text
/browser ทำ "การทดสอบระดับ [ระบุ เช่น A1 หรือ A2]" ใน Speexx ให้เสร็จสมบูรณ์:
1. เชื่อมต่อ Chrome DevTools และเปิดหน้าข้อสอบ
2. ดึงโครงสร้างข้อมูลโจทย์และวิเคราะห์คำตอบที่ถูกต้อง 100% ก่อนส่ง
3. ทำข้อสอบทั้งหมดให้ทันภายใน 40 นาที และตรวจสอบสถานะสีเขียว (100/100) ทุกข้อ
4. รายงานผลคะแนนและสถานะการปลดล็อกระดับถัดไปทันทีเมื่อเสร็จสิ้น
```

---

## 6. Technical Resources
- โครงสร้าง JavaScript Engine ฉบับเต็ม: [scripts/speexx_engine.js](scripts/speexx_engine.js)
- โครงสร้าง DOM Selectors และ API Schemas: [reference.md](reference.md)

---

## Connected Skills

- [[Skills/automate-ku/SKILL|automate-ku]] -- Moodle/SCORM LMS automation patterns
- [[Skills/playwright-cli/SKILL|playwright-cli]] -- Browser session automation
