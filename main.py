import customtkinter as ctk
from tkinter import messagebox, filedialog
import csv

from diagnosis import predict_disease
from database import create_database, save_patient, get_history


# ---------------- APPEARANCE ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

BG = "#0B1120"
SIDEBAR = "#111827"
CARD = "#17243A"
PURPLE = "#8B5CF6"
CYAN = "#38BDF8"
GREEN = "#34D399"
WHITE = "#F8FAFC"
MUTED = "#94A3B8"

root = ctk.CTk()
root.title("MediScan | AI Medical Assistant")
root.geometry("1250x780")
root.minsize(1050, 680)
root.configure(fg_color=BG)

# ---------------- LAYOUT ----------------

sidebar = ctk.CTkFrame(
    root, width=230, corner_radius=0, fg_color=SIDEBAR
)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

main = ctk.CTkFrame(root, fg_color=BG, corner_radius=0)
main.pack(side="right", fill="both", expand=True)

topbar = ctk.CTkFrame(main, fg_color=BG, corner_radius=0)
topbar.pack(fill="x", padx=30, pady=(20, 5))

ctk.CTkLabel(
    topbar,
    text="MEDICAL ANALYTICS",
    text_color=MUTED,
    font=("Segoe UI", 12, "bold")
).pack(side="left")

ctk.CTkLabel(
    topbar,
    text="● SYSTEM ONLINE",
    text_color=GREEN,
    font=("Times New Roman", 11, "bold")
).pack(side="right")

content = ctk.CTkFrame(main, fg_color=BG, corner_radius=0)
content.pack(fill="both", expand=True, padx=30, pady=20)


# ---------------- HELPERS ----------------

def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


def heading(title, subtitle):
    ctk.CTkLabel(
        content, text=title,
        font=("Segoe UI", 26, "bold"),
        text_color=WHITE
    ).pack(anchor="w")

    ctk.CTkLabel(
        content, text=subtitle,
        font=("Segoe UI", 12),
        text_color=MUTED
    ).pack(anchor="w", pady=(5, 20))


def card(parent):
    return ctk.CTkFrame(
        parent,
        fg_color=CARD,
        corner_radius=16,
        border_width=1,
        border_color="#293A54"
    )


def button(parent, text, command, color=PURPLE):
    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=color,
        hover_color="#6D45C5",
        text_color=WHITE,
        corner_radius=10,
        height=42,
        font=("Segoe UI", 12, "bold")
    )


# ---------------- DASHBOARD ----------------

def dashboard():
    clear_content()

    heading(
        "Welcome to MediScan 👋",
        "Your intelligent healthcare assistant dashboard"
    )

    banner = ctk.CTkFrame(
        content, fg_color="#29204A", corner_radius=18
    )
    banner.pack(fill="x", pady=(0, 22))

    ctk.CTkLabel(
        banner,
        text="AI MEDICAL ASSISTANT",
        text_color="#C4B5FD",
        font=("Segoe UI", 12, "bold")
    ).pack(anchor="w", padx=25, pady=(22, 5))

    ctk.CTkLabel(
        banner,
        text="Understand symptoms.\nExplore health information.",
        text_color=WHITE,
        font=("Segoe UI", 25, "bold"),
        justify="left"
    ).pack(anchor="w", padx=25, pady=8)

    ctk.CTkLabel(
        banner,
        text="An educational symptom-matching application",
        text_color="#C4B5FD",
        font=("Segoe UI", 11)
    ).pack(anchor="w", padx=25, pady=(0, 22))

    records = get_history()
    total = len(records)
    latest = records[0][1] if records else "No records"

    stats = ctk.CTkFrame(content, fg_color=BG)
    stats.pack(fill="x", pady=5)

    values = [
        ("TOTAL RECORDS", total, PURPLE),
        ("LATEST PATIENT", latest, CYAN),
        ("SYSTEM STATUS", "ACTIVE", GREEN)
    ]

    for title, value, color in values:
        box = card(stats)
        box.pack(side="left", fill="both", expand=True, padx=(0, 12))

        ctk.CTkLabel(
            box, text=title,
            text_color=MUTED,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=18, pady=(18, 5))

        ctk.CTkLabel(
            box, text=str(value),
            text_color=color,
            font=("Segoe UI", 21, "bold")
        ).pack(anchor="w", padx=18, pady=(0, 18))

    ctk.CTkLabel(
        content,
        text="QUICK ACCESS",
        text_color=WHITE,
        font=("Segoe UI", 15, "bold")
    ).pack(anchor="w", pady=(25, 12))

    quick = ctk.CTkFrame(content, fg_color=BG)
    quick.pack(fill="x")

    button(quick, "＋ New Diagnosis", new_diagnosis).pack(
        side="left", padx=(0, 12)
    )
    button(quick, "Patient History", history_page, CARD).pack(
        side="left", padx=(0, 12)
    )
    button(quick, "Export Reports", reports_page, CARD).pack(
        side="left"
    )

    ctk.CTkLabel(
        content,
        text="Educational use only. Not a substitute for professional medical advice.",
        text_color=MUTED,
        font=("Segoe UI", 10)
    ).pack(anchor="w", pady=30)


# ---------------- NEW DIAGNOSIS ----------------

def new_diagnosis():
    clear_content()

    heading(
        "New Symptom Assessment",
        "Enter patient information and select symptoms"
    )

    form = card(content)
    form.pack(fill="both", expand=True, pady=5)

    ctk.CTkLabel(
        form, text="PATIENT INFORMATION",
        text_color=CYAN,
        font=("Segoe UI", 13, "bold")
    ).pack(anchor="w", padx=22, pady=(20, 10))

    name_entry = ctk.CTkEntry(
        form, placeholder_text="Enter patient name",
        height=42, width=350
    )
    name_entry.pack(anchor="w", padx=22, pady=7)

    age_entry = ctk.CTkEntry(
        form, placeholder_text="Enter patient age",
        height=42, width=350
    )
    age_entry.pack(anchor="w", padx=22, pady=7)

    ctk.CTkLabel(
        form, text="SELECT SYMPTOMS",
        text_color=CYAN,
        font=("Segoe UI", 13, "bold")
    ).pack(anchor="w", padx=22, pady=(20, 10))

    symptoms = [
        "fever", "cough", "fatigue",
        "sneezing", "runny nose", "sore throat",
        "body pain", "headache", "nausea",
        "sensitivity to light", "itchy eyes",
        "vomiting", "stomach pain", "diarrhea"
    ]

    symptom_vars = {}

    symptom_frame = ctk.CTkFrame(form, fg_color="transparent")
    symptom_frame.pack(anchor="w", padx=22)

    for index, symptom in enumerate(symptoms):
        var = ctk.BooleanVar(value=False)

        check = ctk.CTkCheckBox(
            symptom_frame,
            text=symptom.title(),
            variable=var,
            text_color=WHITE,
            checkbox_width=20,
            checkbox_height=20,
            font=("Segoe UI", 11)
        )

        check.grid(
            row=index // 4,
            column=index % 4,
            padx=15,
            pady=12,
            sticky="w"
        )

        symptom_vars[symptom] = var

    def submit():
        name = name_entry.get().strip()
        age = age_entry.get().strip()

        selected = [
            symptom for symptom, var in symptom_vars.items()
            if var.get()
        ]

        if not name:
            messagebox.showwarning("Missing Name", "Enter patient name.")
            return

        if not age.isdigit() or not 1 <= int(age) <= 120:
            messagebox.showwarning(
                "Invalid Age", "Enter an age between 1 and 120."
            )
            return

        if not selected:
            messagebox.showwarning(
                "Missing Symptoms", "Select at least one symptom."
            )
            return

        try:
            disease, results = predict_disease(selected)
            save_patient(name, int(age), ", ".join(selected), disease)
            result_page(name, age, selected, disease, results)
        except Exception as error:
            messagebox.showerror("Error", str(error))

    button(
        form, "ANALYZE SYMPTOMS  →", submit
    ).pack(anchor="w", padx=22, pady=22)


# ---------------- RESULT PAGE ----------------

def result_page(name, age, selected, disease, results):
    clear_content()

    heading("Assessment Results", "Symptom matching summary")

    box = card(content)
    box.pack(fill="x", pady=5)

    ctk.CTkLabel(
        box, text="PATIENT DETAILS",
        text_color=CYAN,
        font=("Segoe UI", 12, "bold")
    ).pack(anchor="w", padx=22, pady=(20, 5))

    ctk.CTkLabel(
        box, text=f"{name}  |  Age: {age}",
        text_color=WHITE,
        font=("Segoe UI", 16, "bold")
    ).pack(anchor="w", padx=22, pady=5)

    ctk.CTkLabel(
        box, text="TOP MATCHING CONDITION",
        text_color=MUTED,
        font=("Segoe UI", 11, "bold")
    ).pack(anchor="w", padx=22, pady=(22, 5))

    ctk.CTkLabel(
        box, text=disease,
        text_color=PURPLE,
        font=("Segoe UI", 25, "bold")
    ).pack(anchor="w", padx=22, pady=5)

    ctk.CTkLabel(
        box, text="Symptom matching scores",
        text_color=WHITE,
        font=("Segoe UI", 14, "bold")
    ).pack(anchor="w", padx=22, pady=(20, 10))

    for condition, score in sorted(
        results.items(), key=lambda item: item[1], reverse=True
    ):
        row = ctk.CTkFrame(box, fg_color="transparent")
        row.pack(fill="x", padx=22, pady=5)

        ctk.CTkLabel(
            row, text=condition,
            text_color=WHITE
        ).pack(side="left")

        ctk.CTkLabel(
            row, text=f"{score:.1f}%",
            text_color=CYAN
        ).pack(side="right")

        bar = ctk.CTkProgressBar(
            box, progress_color=PURPLE,
            fg_color="#293A54", height=10
        )
        bar.pack(fill="x", padx=22, pady=(2, 8))
        bar.set(score / 100)

    ctk.CTkLabel(
        box,
        text="Selected symptoms: " + ", ".join(selected),
        text_color=MUTED,
        wraplength=750
    ).pack(anchor="w", padx=22, pady=15)

    ctk.CTkLabel(
        box,
        text="Educational matching score only — not a medical probability or diagnosis.",
        text_color=MUTED,
        font=("Segoe UI", 10)
    ).pack(anchor="w", padx=22, pady=(0, 20))

    button(content, "＋ NEW ASSESSMENT", new_diagnosis).pack(
        anchor="w", pady=15
    )


# ---------------- HISTORY ----------------

def history_page():
    clear_content()

    heading("Patient History", "Previously saved assessment records")

    button(content, "↻ REFRESH HISTORY", history_page, CARD).pack(
        anchor="w", pady=(0, 15)
    )

    table = ctk.CTkScrollableFrame(
        content, fg_color=CARD, corner_radius=14
    )
    table.pack(fill="both", expand=True)

    headers = ["ID", "Name", "Age", "Symptoms", "Condition", "Date"]

    for col, header in enumerate(headers):
        ctk.CTkLabel(
            table,
            text=header,
            text_color=CYAN,
            font=("Segoe UI", 11, "bold"),
            width=120
        ).grid(row=0, column=col, padx=5, pady=12)

    for row_index, record in enumerate(get_history(), start=1):
        for col_index, value in enumerate(record):
            ctk.CTkLabel(
                table,
                text=str(value),
                text_color=WHITE,
                width=120,
                wraplength=120
            ).grid(
                row=row_index,
                column=col_index,
                padx=5,
                pady=10
            )


# ---------------- REPORTS ----------------

def reports_page():
    clear_content()

    heading("Reports & Export", "Download assessment records")

    records = get_history()

    box = card(content)
    box.pack(fill="x")

    ctk.CTkLabel(
        box, text="REPORT SUMMARY",
        text_color=CYAN,
        font=("Segoe UI", 13, "bold")
    ).pack(anchor="w", padx=22, pady=(20, 8))

    ctk.CTkLabel(
        box, text=f"Total saved records: {len(records)}",
        text_color=WHITE,
        font=("Segoe UI", 18, "bold")
    ).pack(anchor="w", padx=22, pady=8)

    def export_csv():
        if not records:
            messagebox.showinfo("No Data", "No records available.")
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            initialfile="medical_reports.csv"
        )

        if not path:
            return

        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "ID", "Name", "Age", "Symptoms", "Condition", "Date"
            ])
            writer.writerows(records)

        messagebox.showinfo(
            "Success", "CSV report exported successfully!"
        )

    button(
        box, "⇩ EXPORT CSV REPORT", export_csv, GREEN
    ).pack(anchor="w", padx=22, pady=20)


# ---------------- SIDEBAR ----------------

ctk.CTkLabel(
    sidebar,
    text="✚ MediScan",
    text_color=WHITE,
    font=("Segoe UI", 24, "bold")
).pack(anchor="w", padx=22, pady=(30, 5))

ctk.CTkLabel(
    sidebar,
    text="AI MEDICAL ASSISTANT",
    text_color=CYAN,
    font=("Segoe UI", 10, "bold")
).pack(anchor="w", padx=25, pady=(0, 40))


def nav_button(text, command):
    ctk.CTkButton(
        sidebar,
        text=text,
        command=command,
        fg_color="transparent",
        hover_color=CARD,
        text_color=WHITE,
        anchor="w",
        height=48,
        corner_radius=10,
        font=("Segoe UI", 13)
    ).pack(fill="x", padx=12, pady=4)


nav_button("⌂   Dashboard", dashboard)
nav_button("＋   New Diagnosis", new_diagnosis)
nav_button("▤   Patient History", history_page)
nav_button("⇩   Reports", reports_page)

ctk.CTkLabel(
    sidebar,
    text="MediScan v2.0\nEducational Project",
    text_color=MUTED,
    font=("Segoe UI", 10)
).pack(side="bottom", anchor="w", padx=22, pady=25)


# ---------------- START ----------------

create_database()
dashboard()
root.mainloop()