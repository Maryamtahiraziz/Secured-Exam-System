import tkinter as tk
from tkinter import messagebox
import sqlite3
from tkinter import filedialog
from tkinter import messagebox
from sha256_hash import generate_hash
from AES_Encryption import encrypt_file
from rsa_signature import sign_file
from audit_log import write_log
from time_lock import is_exam_time_allowed
from rsa_signature import verify_signature
from AES_Encryption import decrypt_file
from datetime import datetime

def login():
    username = username_entry.get()
    password = password_entry.get()
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT role FROM users WHERE username=? AND password=?",
        (username, password)
    )
    result = cursor.fetchone()
    conn.close()
    if result:
        role = result[0]
        messagebox.showinfo(
            "Login Success",
            f"Welcome {role}"
        )
        if role == "admin":
            open_admin_dashboard()
        elif role == "teacher":
            open_teacher_dashboard()
        elif role == "student":
            open_student_dashboard()
    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password"
        )
def open_admin_dashboard():
    admin_window = tk.Toplevel(root)
    admin_window.title("Admin Dashboard")
    admin_window.geometry("500x400")
    tk.Label(
        admin_window,
        text="Admin Dashboard",
        font=("Arial", 18)
    ).pack(pady=20)
def upload_paper():
    file_path = filedialog.askopenfilename()
    if not file_path:
        return
    try:
        hash_value = generate_hash(file_path)
        encrypted_file = encrypt_file(file_path)
        signature_file = sign_file(file_path)
        write_log(
            "teacher",
            f"Uploaded {file_path}"
        )
        messagebox.showinfo(
            "Success",
            f"Paper Secured Successfully\n\n"
            f"Hash:\n{hash_value[:20]}...\n\n"
            f"Encrypted File:\n{encrypted_file}\n\n"
            f"Signature:\n{signature_file}"
        )
    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )
def open_teacher_dashboard():
    teacher_window = tk.Toplevel(root)
    teacher_window.title("Teacher Dashboard")
    teacher_window.geometry("600x400")
    tk.Label(
        teacher_window,
        text="Teacher Dashboard",
        font=("Arial", 18)
    ).pack(pady=20)
    tk.Button(
        teacher_window,
        text="Upload & Secure Exam Paper",
        command=upload_paper,
        width=30,
        height=2
    ).pack(pady=20)
def verify_exam_signature():
    file_path = filedialog.askopenfilename(
        title="Select Original File"
    )
    if not file_path:
        return
    signature_file = filedialog.askopenfilename(
        title="Select Signature File"
    )
    if not signature_file:
        return
    result = verify_signature(
        file_path,
        signature_file
    )
    if result:
        messagebox.showinfo(
            "Success",
            "Digital Signature Verified"
        )
    else:
        messagebox.showerror(
            "Failed",
            "Signature Verification Failed"
        )
def decrypt_exam_paper():
    exam_datetime = datetime(2024, 1, 1, 0, 0)
    if not is_exam_time_allowed(exam_datetime):
        messagebox.showerror(
            "Access Denied",
            "Exam Time Not Started Yet"
        )
        return
    file_path = filedialog.askopenfilename()
    if not file_path:
        return
    decrypted_file = decrypt_file(file_path)
    write_log(
        "student",
        f"Decrypted {file_path}"
    )
    messagebox.showinfo(
        "Success",
        f"Decrypted File:\n{decrypted_file}"
    )
def open_student_dashboard():
    student_window = tk.Toplevel(root)
    student_window.title("Student Dashboard")
    student_window.geometry("600x400")
    tk.Label(
        student_window,
        text="Student Dashboard",
        font=("Arial", 18)
    ).pack(pady=20)
    tk.Button(
        student_window,
        text="Verify Signature",
        command=verify_exam_signature,
        width=25,
        height=2
    ).pack(pady=10)
    tk.Button(
        student_window,
        text="Decrypt Exam Paper",
        command=decrypt_exam_paper,
        width=25,
        height=2
    ).pack(pady=10)
root = tk.Tk()
root.title("Secure Exam Paper Distribution System")
root.geometry("500x400")
tk.Label(
    root,
    text="Login",
    font=("Arial", 20)
).pack(pady=20)
tk.Label(
    root,
    text="Username"
).pack()
username_entry = tk.Entry(root)
username_entry.pack()
tk.Label(
    root,
    text="Password"
).pack()
password_entry = tk.Entry(
    root,
    show="*"
)
password_entry.pack()
tk.Button(
    root,
    text="Login",
    command=login
).pack(pady=20)
root.mainloop()