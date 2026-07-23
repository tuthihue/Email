# python_generate_gui.py
import os
import re
from tkinter import *
from tkinter import ttk, messagebox
from docxtpl import DocxTemplate

# =========================
# CONFIG
# =========================
OUTPUT_FOLDER = "output_files"

TEMPLATE_MAP = {
    "Cơ Bản": "template_bangiao.docx",
    "Chuyên Nghiệp": "template_bangiao.docx",
    "Cao Cấp": "template_bangiao.docx"
}

GOI_FILENAME_MAP = {
    "Cơ Bản": "COBAN",
    "Chuyên Nghiệp": "CHUYENNGHIEP",
    "Cao Cấp": "CAOCAP"
}

CC_OPTIONS = [
    "alobo.kd07@gmail.com",
    "alobo.kd08@gmail.com",
    "alobo.hunt01@gmail.com",
    "hunt01.alobo@gmail.com"
]

# =========================
# UTILS
# =========================
def sanitize_filename(name: str) -> str:
    name = str(name).strip()
    return re.sub(r'[\\/:"*?<>|]+', "", name)


def parse_emails(text):
    if not text:
        return []
    emails = re.split(r'[;,]+', text)
    return [e.strip() for e in emails if e.strip()]


# =========================
# CREATE DOCX
# =========================
def create_docx_record(record):
    goi = record.get("goi", "Cơ Bản")
    template = TEMPLATE_MAP.get(goi)

    if not template or not os.path.exists(template):
        raise FileNotFoundError(f"Không tìm thấy template cho gói: {goi}")

    doc = DocxTemplate(template)

    # đảm bảo fill đúng các field trong file word
    context = {
        "stt": record.get("stt", ""),
        "tensan": record.get("tensan", ""),
        "username": record.get("username", ""),
        "password": record.get("password", ""),
        "id": record.get("id", ""),
        "goi": record.get("goi", ""),
        "email": record.get("email", ""),
        "ngayky": record.get("ngayky", "")
    }

    doc.render(context)

    stt = record.get("stt", "")
    tensan = sanitize_filename(record.get("tensan", ""))
    goi_safe = GOI_FILENAME_MAP.get(goi, "GOI")

    filename = f"{stt}_HDSD_{tensan}_{goi_safe}.docx"

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    path = os.path.join(OUTPUT_FOLDER, filename)

    doc.save(path)
    return path, filename


# =========================
# GUI
# =========================
root = Tk()
root.title("ALOBO - Generate DOCX")
root.geometry("900x750")

records = []

# =========================
# FORM
# =========================
frm = Frame(root)
frm.pack(padx=12, pady=8, fill=X)

Label(frm, text="STT").grid(row=0, column=0, sticky=W)
entry_stt = Entry(frm, width=20)
entry_stt.grid(row=0, column=1, padx=6)

Label(frm, text="Tên sân").grid(row=0, column=2, sticky=W)
entry_tensan = Entry(frm, width=35)
entry_tensan.grid(row=0, column=3, padx=6)

Label(frm, text="Username").grid(row=1, column=0, sticky=W)
entry_username = Entry(frm, width=20)
entry_username.grid(row=1, column=1, padx=6)

Label(frm, text="Password").grid(row=1, column=2, sticky=W)
entry_password = Entry(frm, width=35)
entry_password.grid(row=1, column=3, padx=6)

Label(frm, text="ID sân").grid(row=2, column=0, sticky=W)
entry_id = Entry(frm, width=20)
entry_id.grid(row=2, column=1, padx=6)

Label(frm, text="Gói").grid(row=2, column=2, sticky=W)
combo_goi = ttk.Combobox(
    frm,
    values=list(TEMPLATE_MAP.keys()),
    state="readonly",
    width=32
)
combo_goi.set("Cơ Bản")
combo_goi.grid(row=2, column=3, padx=6)

Label(frm, text="Email khách").grid(row=3, column=0, sticky=W)
entry_email = Entry(frm, width=35)
entry_email.grid(row=3, column=1, columnspan=3, padx=6, sticky=W)

Label(frm, text="CC chính").grid(row=4, column=0, sticky=W)
combo_cc = ttk.Combobox(
    frm,
    values=CC_OPTIONS,
    state="readonly",
    width=32
)
combo_cc.grid(row=4, column=1, columnspan=3, padx=6, sticky=W)
combo_cc.set("")

Label(frm, text="CC thêm (, ;)").grid(row=5, column=0, sticky=W)
entry_cc_extra = Entry(frm, width=50)
entry_cc_extra.grid(row=5, column=1, columnspan=3, padx=6, sticky=W)

Label(frm, text="Ngày ký").grid(row=6, column=0, sticky=W)
entry_ngayky = Entry(frm, width=35)
entry_ngayky.grid(row=6, column=1, columnspan=3, padx=6, sticky=W)

# =========================
# TEXT DISPLAY
# =========================
text_frame = Frame(root)
text_frame.pack(padx=12, pady=8, fill=BOTH, expand=True)

scroll = Scrollbar(text_frame)
scroll.pack(side=RIGHT, fill=Y)

txt = Text(text_frame, yscrollcommand=scroll.set, wrap="none")
txt.pack(fill=BOTH, expand=True)

scroll.config(command=txt.yview)

# =========================
# CLEAR FORM
# =========================
def clear_form():
    entry_stt.delete(0, END)
    entry_tensan.delete(0, END)
    entry_username.delete(0, END)
    entry_password.delete(0, END)
    entry_id.delete(0, END)
    entry_email.delete(0, END)
    entry_cc_extra.delete(0, END)
    entry_ngayky.delete(0, END)

    combo_goi.set("Cơ Bản")
    combo_cc.set("")


# =========================
# ADD RECORD
# =========================
def add_record():
    selected_cc = combo_cc.get().strip()
    extra_cc = parse_emails(entry_cc_extra.get())

    all_cc = []
    if selected_cc:
        all_cc.append(selected_cc)

    all_cc.extend(extra_cc)
    all_cc = list(set(all_cc))

    record = {
        "stt": entry_stt.get().strip(),
        "tensan": entry_tensan.get().strip(),
        "username": entry_username.get().strip(),
        "password": entry_password.get().strip(),
        "id": entry_id.get().strip(),
        "goi": combo_goi.get().strip(),
        "email": entry_email.get().strip(),
        "ngayky": entry_ngayky.get().strip(),
        "cc_list": all_cc
    }

    if not record["stt"] or not record["tensan"]:
        messagebox.showerror("Lỗi", "Thiếu STT hoặc Tên sân")
        return

    try:
        path, filename = create_docx_record(record)
        records.append(record)

        txt.insert(
            END,
            f'username: "{record["username"]}",\n'
            f'password: "{record["password"]}",\n'
            f'id: "{record["id"]}",\n'
            f'tenSan: "{record["tensan"]}",\n'
            f'goi: "{record["goi"]}",\n'
            f'email: "{record["email"]}",\n'
            f'ngayKy: "{record["ngayky"]}",\n'
            f'filename: "{filename}",\n'
            f'path: "{path}",\n'
            f'cc_list: {record["cc_list"]}\n'
            "-----------------------------\n"
        )

        clear_form()
        messagebox.showinfo("Thành công", f"Đã tạo file:\n{filename}")

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


# =========================
# BUTTONS
# =========================
btn = Frame(root)
btn.pack(padx=12, pady=8, fill=X)

Button(
    btn,
    text="Add & Generate File",
    command=add_record,
    bg="#1976D2",
    fg="white"
).pack(side=LEFT, padx=6)

Button(
    btn,
    text="Clear Form",
    command=clear_form,
    bg="#9E9E9E",
    fg="white"
).pack(side=LEFT, padx=6)

# =========================
# RUN
# =========================
root.mainloop()