import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import customtkinter as ctk
from tkinter import filedialog

from core.comparator import compare_docs

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

file1_path = ""
file2_path = ""


# 📂 File selection
def select_file1():
    global file1_path
    file1_path = filedialog.askopenfilename()
    label1.configure(text=file1_path.split("/")[-1])


def select_file2():
    global file2_path
    file2_path = filedialog.askopenfilename()
    label2.configure(text=file2_path.split("/")[-1])


# 🧠 Run comparison
def run_comparison():
    if not file1_path or not file2_path:
        result_label.insert("end", "⚠️ Select both files\n")
        return

    result = compare_docs(file1_path, file2_path)

    result_label.delete("1.0", "end")

    result_label.insert("end", f"Exact Match: {result['exact_match']}\n")
    result_label.insert("end", f"TF-IDF: {result['tfidf_score']*100:.2f}%\n")
    result_label.insert("end", f"AI: {result['ai_score']*100:.2f}%\n\n")

    for item in result["differences"]:
        if item["type"] == "removed":
            result_label.insert("end", f"❌ {item['text']}\n", "red")
        else:
            result_label.insert("end", f"✅ {item['text']}\n", "green")


# 💾 Save TXT
def save_results():
    content = result_label.get("1.0", "end").strip()
    if not content:
        return

    file_path = filedialog.asksaveasfilename(defaultextension=".txt")

    if file_path:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)


# 📄 Save PDF
def save_as_pdf():
    from reportlab.platypus import SimpleDocTemplate, Paragraph
    from reportlab.lib.styles import getSampleStyleSheet

    content = result_label.get("1.0", "end").strip()
    if not content:
        return

    file_path = filedialog.asksaveasfilename(defaultextension=".pdf")

    if file_path:
        doc = SimpleDocTemplate(file_path)
        styles = getSampleStyleSheet()

        story = []
        for line in content.split("\n"):
            story.append(Paragraph(line, styles["Normal"]))

        doc.build(story)


# 🖥️ UI
app = ctk.CTk()
app.title("AI Document Comparator")
app.geometry("700x600")

title = ctk.CTkLabel(app, text="📄 AI Document Comparator", font=("Arial", 24, "bold"))
title.pack(pady=15)

frame = ctk.CTkFrame(app)
frame.pack(pady=10, padx=20, fill="both", expand=True)

file_section = ctk.CTkLabel(frame, text="📂 Select Files", font=("Arial", 16, "bold"))
file_section.pack(pady=10)

btn1 = ctk.CTkButton(frame, text="Select First File", command=select_file1)
btn1.pack(pady=10)

label1 = ctk.CTkLabel(frame, text="No file selected")
label1.pack()

btn2 = ctk.CTkButton(frame, text="Select Second File", command=select_file2)
btn2.pack(pady=10)

label2 = ctk.CTkLabel(frame, text="No file selected")
label2.pack()

compare_btn = ctk.CTkButton(frame, text="Compare Documents", command=run_comparison)
compare_btn.pack(pady=20)

save_btn = ctk.CTkButton(frame, text="💾 Save Results", command=save_results)
save_btn.pack(pady=5)

pdf_btn = ctk.CTkButton(frame, text="📄 Export as PDF", command=save_as_pdf)
pdf_btn.pack(pady=5)

divider = ctk.CTkLabel(frame, text="─" * 40)
divider.pack(pady=10)

result_title = ctk.CTkLabel(frame, text="📊 Results", font=("Arial", 16, "bold"))
result_title.pack(pady=5)

result_label = ctk.CTkTextbox(frame, width=620, height=280, corner_radius=10)
result_label.pack(pady=10)

result_label.tag_config("red", foreground="red")
result_label.tag_config("green", foreground="green")
result_label.tag_config("white", foreground="white")

app.mainloop()