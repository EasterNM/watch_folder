import os
import sys
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# --- 1. สร้างตัวจัดการเหตุการณ์ (Event Handler) ---

class NewFileHandler(FileSystemEventHandler):
    """
    คลาสนี้จะถูกเรียกโดย Watchdog เมื่อมี "เหตุการณ์" เกิดขึ้น
    """

    def on_created(self, event):
        """
        ฟังก์ชันนี้จะทำงาน "เมื่อมีไฟล์/โฟลเดอร์ใหม่ถูกสร้างขึ้น"
        """
        # 1. เราสนใจเฉพาะ "ไฟล์" (ข้ามโฟลเดอร์)
        if event.is_directory:
            print(f"[+] (ตรวจพบโฟลเดอร์ใหม่: {os.path.basename(event.src_path)})")
            return

        # 2. ถ้าเป็นไฟล์ ให้รายงานผล
        print(f"[!] ตรวจพบไฟล์ใหม่: {event.src_path}")
        
        # (คุณสามารถเพิ่มโค้ดให้สคริปต์นี้ทำงานอื่นต่อได้ที่นี่)
        # เช่น:
        # if event.src_path.endswith('.zip'):
        #     print(" -> เป็นไฟล์ Zip! กำลังสั่งแตกไฟล์...")
        #     # (เรียกฟังก์ชันแตกไฟล์ของคุณ)

# --- 2. ส่วนหลักของโปรแกรม (Main Program) ---
if __name__ == "__main__":
    print("--- 👁️ Watch Folder Script ---")
    
    # 1. ถาม Path
    watch_path = input("ป้อน Path โฟลเดอร์ที่ต้องการเฝ้าดู (เช่น D:\\Downloads): ").strip()
    if not os.path.isdir(watch_path):
        print(f"!! ERROR: ไม่พบ Path '{watch_path}' หรือไม่ใช่โฟลเดอร์")
        sys.exit()

    print(f"กำลังเฝ้าดูโฟลเดอร์: {watch_path}")
    print("... (สคริปต์นี้จะทำงานไปเรื่อยๆ) ...")
    print("กด [Ctrl+C] เพื่อหยุดการทำงาน")
    print("-" * 30)

    # 2. สร้าง Handler และ Observer
    event_handler = NewFileHandler()
    observer = Observer()
    
    # 3. กำหนดตารางงาน
    # (recursive=True หมายถึง เฝ้าดู "โฟลเดอร์ย่อย" ข้างในด้วย)
    observer.schedule(event_handler, watch_path, recursive=True)
    
    # 4. เริ่มการเฝ้าดู
    observer.start()
    
    # 5. ทำให้สคริปต์รันค้างไว้
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        # (เมื่อผู้ใช้กด Ctrl+C)
        observer.stop()
        print("\n" + "-" * 30)
        print("กำลังหยุดการเฝ้าดู...")
    
    observer.join()
    print("ปิดโปรแกรมเรียบร้อย")