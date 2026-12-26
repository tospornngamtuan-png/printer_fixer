import subprocess
import tkinter as tk
from tkinter import messagebox


def setup_and_connect():
  target = entry_target.get().strip()

  if not target:
    messagebox.showerror(
        "ข้อผิดพลาด", "กรุณากรอก IP Address หรือชื่อเครื่อง (Hostname)"
    )
    return

  # ล้าง Credential เก่าของ Target นี้ก่อน (ถ้ามี) เพื่อป้องกันการชนกัน
  subprocess.run(
      ["cmdkey", f"/delete:{target}"],
      capture_output=True,
      text=True,
      shell=True,
  )

  # เพิ่ม Windows Credential ใหม่ด้วย User: guest และรหัสผ่านว่างเปล่า
  cmd_add = f'cmdkey /add:{target} /user:guest /pass:'
  result = subprocess.run(
      cmd_add, capture_output=True, text=True, shell=True
  )

  if result.returncode == 0:
    # เปิดหน้าต่างเชื่อมต่อเครื่องพิมพ์ (UNC Path) ทันที
    unc_path = f"\\\\{target}"
    subprocess.Popen(f'explorer "{unc_path}"', shell=True)
    messagebox.showinfo(
        "สำเร็จ",
        f"บันทึก Credential สำหรับ {target} เรียบร้อยแล้ว!\nกำลังเปิดหน้าต่าง"
        " Printer...",
    )
    root.destroy()
  else:
    messagebox.showerror(
        "เกิดข้อผิดพลาด",
        f"ไม่สามารถบันทึก Credential ได้:\n{result.stderr}",
    )


# สร้างหน้าต่างโปรแกรม (GUI)
root = tk.Tk()
root.title("Add Printer Credential Fixer")
root.geometry("380x180")
root.resizable(False, False)

# จัดให้อยู่กลางจอ
root.eval(
    "tk::PlaceWindow . center"
)  # หมายเหตุ: ใช้สำหรับจัดกึ่งกลางหน้าจอเบื้องต้น

# Label และ Input สำหรับกรอก IP / ชื่อเครื่อง
label_instruction = tk.Label(
    root,
    text="กรอก IP Address หรือชื่อเครื่องเซิร์ฟเวอร์\n(เช่น 192.168.1.100"
    " หรือ SNN-SERVER)",
    justify="left",
)
label_instruction.pack(pady=10)

entry_target = tk.Entry(root, width=35, font=("Arial", 12))
entry_target.pack(pady=5)
entry_target.focus()

# ปุ่มตกลง
btn_submit = tk.Button(
    root,
    text="ตกลง / เชื่อมต่อ",
    command=setup_and_connect,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold"),
    width=20,
    height=1,
)
btn_submit.pack(pady=10)

# รันโปรแกรม
root.mainloop()