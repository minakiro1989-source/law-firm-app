import os
import sys
import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

# 1. إعداد قاعدة البيانات الداخلية لحفظ القضايا والجلسات
db_path = os.path.join(os.path.expanduser('~'), 'Desktop', 'office_database.db')
conn = sqlite3.connect(db_path, check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS cases (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        case_num TEXT, case_year TEXT, court TEXT, circle TEXT,
        client TEXT, client_role TEXT, opponent TEXT, opponent_role TEXT,
        subject TEXT, file_num TEXT, roll TEXT, session_date TEXT, decision TEXT
    )
''')
conn.commit()

# 2. الدوال البرمجية لإدارة السيستم
def حفظ_القضية():
    if not entry_case_num.get() or not entry_court.get():
        messagebox.showwarning("تنبيه", "برجاء إدخال رقم القضية والمحكمة على الأقل!")
        return
    try:
        cursor.execute('''
            INSERT INTO cases (case_num, case_year, court, circle, client, client_role, opponent, opponent_role, subject, file_num, roll, session_date, decision)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (entry_case_num.get(), entry_case_year.get(), entry_court.get(), entry_circle.get(),
              entry_client.get(), entry_client_role.get(), entry_opponent.get(), entry_opponent_role.get(),
              entry_subject.get(), entry_file_num.get(), entry_roll.get(), entry_session_date.get(), entry_decision.get()))
        conn.commit()
        messagebox.showinfo("نجاح", f"تم حفظ القضية رقم {entry_case_num.get()} داخل قاعدة بيانات السيستم!")
        تحديث_الجدول()
        تفريغ_الخانات()
    except Exception as e:
        messagebox.showerror("خطأ", f"حدث خطأ أثناء الحفظ: {str(e)}")

def تحديث_الجدول():
    for item in tree.get_children():
        tree.delete(item)
    cursor.execute("SELECT file_num, case_num, case_year, court, client, opponent, session_date, decision FROM cases")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def تفريغ_الخانات():
    for entry in [entry_case_num, entry_case_year, entry_court, entry_circle, entry_client, entry_client_role, entry_opponent, entry_opponent_role, entry_subject, entry_file_num, entry_roll, entry_session_date, entry_decision]:
        if isinstance(entry, tk.Entry):
            entry.delete(0, tk.END)

# 3. بناء واجهة البرنامج الرسومية للسيستم
root = tk.Tk()
root.title("نظام إدارة مكتب المحاماة الذكي - أ. مينا عادل معوض")
root.geometry("800x650")
root.configure(bg="#f8f9fa")

# دالة مساعدة لعمل حقول البيانات
def add_field(parent, label_text, r, c, w=20):
    lbl = tk.Label(parent, text=label_text, font=("Arial", 10, "bold"), bg="#f8f9fa")
    lbl.grid(row=r, column=c*2+1, padx=5, pady=5, sticky="e")
    ent = tk.Entry(parent, font=("Arial", 10), width=w, justify="right")
    ent.grid(row=r, column=c*2, padx=5, pady=5)
    return ent

frame_info = tk.LabelFrame(root, text=" بيانات الملف والقضية الحالية ", font=("Arial", 11, "bold"), bg="#f8f9fa", fg="#007bff", padx=10, pady=10)
frame_info.pack(fill="x", padx=15, pady=10)

entry_case_num = add_field(frame_info, "رقم القضية:", 0, 2, 15)
entry_case_year = add_field(frame_info, "لسنة:", 0, 1, 10)
entry_file_num = add_field(frame_info, "رقم الملف الداخلي:", 0, 0, 10)

entry_court = add_field(frame_info, "المحكمة:", 1, 2, 15)
entry_circle = add_field(frame_info, "الدائرة:", 1, 1, 10)
entry_subject = add_field(frame_info, "موضوع القضية:", 1, 0, 10)

entry_client = add_field(frame_info, "اسم الموكل:", 2, 2, 15)
entry_client_role = add_field(frame_info, "صفة الموكل:", 2, 1, 10)

entry_opponent = add_field(frame_info, "اسم الخصم:", 3, 2, 15)
entry_opponent_role = add_field(frame_info, "صفة الخصم:", 3, 1, 10)

frame_session = tk.LabelFrame(root, text=" تفاصيل الجلسة الحالية ", font=("Arial", 11, "bold"), bg="#f8f9fa", fg="#ffc107", padx=10, pady=5)
frame_session.pack(fill="x", padx=15, pady=5)

entry_session_date = add_field(frame_session, "تاريخ الجلسة:", 0, 2, 15)
entry_roll = add_field(frame_session, "رول الجلسة:", 0, 1, 10)
entry_decision = add_field(frame_session, "القرار / الإجراء المتخذ:", 0, 0, 25)

btn_save = tk.Button(root, text="حفظ القضية والجلسة في السيستم 💾", font=("Arial", 12, "bold"), bg="#28a745", fg="white", command=حفظ_قضية)
btn_save.pack(fill="x", padx=15, pady=10)

# جدول استعراض القضايا المسجلة (Treeview)
frame_table = tk.LabelFrame(root, text=" أرشيف وجدول قضايا المكتب المسجلة ", font=("Arial", 11, "bold"), bg="#f8f9fa", fg="#6c757d")
frame_table.pack(fill="both", expand=True, padx=15, pady=10)

columns = ("رقم الملف", "رقم القضية", "السنة", "المحكمة", "الموكل", "الخصم", "تاريخ الجلسة", "القرار")
tree = ttk.Treeview(frame_table, columns=columns, show="headings", selectmode="browse")

# ضبط اتجاه الأعمدة لليمين
for col in columns:
    tree.heading(col, text=col, anchor="center")
    tree.column(col, width=95, anchor="center")

tree.pack(fill="both", expand=True, padx=5, pady=5)
تحديث_الجدول()

root.mainloop()