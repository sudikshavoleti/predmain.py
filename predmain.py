import tkinter as tk
from tkinter import messagebox
import csv
import os

DATA_FILE = "machine_data.csv"

BG = "#101827"
CARD = "#1E293B"
WHITE = "#FFFFFF"
CYAN = "#06B6D4"
GREEN = "#22C55E"
RED = "#EF4444"
MUTED = "#94A3B8"


# ---------------- FUNCTIONS ----------------

def check_status():
    try:
        temp = float(temp_entry.get())
        vibration = float(vibration_entry.get())

        if temp < 0 or vibration < 0:
            messagebox.showerror("Error", "Values cannot be negative.")
            return

        if temp > 80 or vibration > 15:
            status = "MAINTENANCE REQUIRED"
            status_label.config(text=status, fg=RED)
            status_icon.config(text="!", fg=RED)

            messagebox.showwarning(
                "Machine Alert",
                "Unusual readings detected!\nMaintenance Required."
            )
        else:
            status = "NORMAL"
            status_label.config(text=status, fg=GREEN)
            status_icon.config(text="OK", fg=GREEN)

        file_exists = os.path.isfile(DATA_FILE)

        with open(DATA_FILE, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Machine ID",
                    "Temperature",
                    "Vibration",
                    "Status"
                ])

            writer.writerow(["M101", temp, vibration, status])

        update_dashboard()

        messagebox.showinfo(
            "Success",
            "Machine readings saved successfully!"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")


def view_records():
    if os.path.isfile(DATA_FILE):
        os.startfile(os.path.abspath(DATA_FILE))
    else:
        messagebox.showinfo("Records", "No records available.")


def dashboard_summary():
    if not os.path.isfile(DATA_FILE):
        messagebox.showinfo("Dashboard", "No records available.")
        return

    normal = 0
    maintenance = 0

    with open(DATA_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Status"] == "NORMAL":
                normal += 1
            else:
                maintenance += 1

    total = normal + maintenance

    messagebox.showinfo(
        "Dashboard Summary",
        "Total Readings: " + str(total) +
        "\nNormal: " + str(normal) +
        "\nMaintenance Required: " + str(maintenance)
    )


def update_dashboard():
    normal = 0
    maintenance = 0

    if os.path.isfile(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["Status"] == "NORMAL":
                    normal += 1
                else:
                    maintenance += 1

    total_value.config(text=str(normal + maintenance))
    normal_value.config(text=str(normal))
    maintenance_value.config(text=str(maintenance))


def create_stat_card(parent, title, color):
    card = tk.Frame(parent, bg=CARD, padx=12, pady=15)
    card.pack(side="left", fill="both", expand=True, padx=6)

    tk.Label(
        card,
        text=title,
        font=("Arial", 10, "bold"),
        fg=MUTED,
        bg=CARD
    ).pack()

    value = tk.Label(
        card,
        text="0",
        font=("Arial", 23, "bold"),
        fg=color,
        bg=CARD
    )
    value.pack(pady=5)

    return value


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("AI Predictive Maintenance System")
root.geometry("850x650")
root.configure(bg=BG)
root.resizable(True, True)


# ---------------- SCROLLABLE AREA ----------------

canvas = tk.Canvas(
    root,
    bg=BG,
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    root,
    orient="vertical",
    command=canvas.yview
)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

content_frame = tk.Frame(canvas, bg=BG)

canvas_window = canvas.create_window(
    (0, 0),
    window=content_frame,
    anchor="nw"
)


def update_scroll_region(event):
    canvas.configure(scrollregion=canvas.bbox("all"))


def resize_content(event):
    canvas.itemconfig(canvas_window, width=event.width)


def mouse_scroll(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


content_frame.bind("<Configure>", update_scroll_region)
canvas.bind("<Configure>", resize_content)
canvas.bind_all("<MouseWheel>", mouse_scroll)


# ---------------- HEADER ----------------

tk.Label(
    content_frame,
    text="INDUSTRIAL AI MONITORING",
    font=("Arial", 11, "bold"),
    fg=CYAN,
    bg=BG
).pack(anchor="w", padx=35, pady=(25, 5))

tk.Label(
    content_frame,
    text="Predictive Maintenance System",
    font=("Arial", 25, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w", padx=35)

tk.Label(
    content_frame,
    text="Machine Health Monitoring Dashboard",
    font=("Arial", 11),
    fg=MUTED,
    bg=BG
).pack(anchor="w", padx=35, pady=5)


# ---------------- MACHINE INFORMATION ----------------

machine_card = tk.Frame(
    content_frame,
    bg=CARD,
    padx=20,
    pady=18
)

machine_card.pack(fill="x", padx=35, pady=15)

tk.Label(
    machine_card,
    text="MACHINE INFORMATION",
    font=("Arial", 11, "bold"),
    fg=CYAN,
    bg=CARD
).pack(anchor="w")

tk.Label(
    machine_card,
    text="Machine ID: M101",
    font=("Arial", 15, "bold"),
    fg=WHITE,
    bg=CARD
).pack(anchor="w", pady=5)


# ---------------- SENSOR INPUTS ----------------

input_frame = tk.Frame(content_frame, bg=BG)
input_frame.pack(fill="x", padx=35, pady=10)


temp_card = tk.Frame(
    input_frame,
    bg=CARD,
    padx=20,
    pady=20
)

temp_card.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 8)
)

tk.Label(
    temp_card,
    text="TEMPERATURE (C)",
    font=("Arial", 11, "bold"),
    fg=WHITE,
    bg=CARD
).pack(anchor="w")

temp_entry = tk.Entry(
    temp_card,
    font=("Arial", 17),
    bg="#334155",
    fg=WHITE,
    insertbackground=WHITE
)

temp_entry.pack(fill="x", pady=15)


vibration_card = tk.Frame(
    input_frame,
    bg=CARD,
    padx=20,
    pady=20
)

vibration_card.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(8, 0)
)

tk.Label(
    vibration_card,
    text="VIBRATION",
    font=("Arial", 11, "bold"),
    fg=WHITE,
    bg=CARD
).pack(anchor="w")

vibration_entry = tk.Entry(
    vibration_card,
    font=("Arial", 17),
    bg="#334155",
    fg=WHITE,
    insertbackground=WHITE
)

vibration_entry.pack(fill="x", pady=15)


# ---------------- CHECK STATUS BUTTON ----------------

tk.Button(
    content_frame,
    text="CHECK MACHINE STATUS",
    command=check_status,
    font=("Arial", 12, "bold"),
    bg=CYAN,
    fg=BG,
    padx=25,
    pady=14,
    relief="flat"
).pack(pady=18)


# ---------------- MACHINE CONDITION ----------------

result_card = tk.Frame(
    content_frame,
    bg=CARD,
    padx=20,
    pady=18
)

result_card.pack(fill="x", padx=35, pady=10)

tk.Label(
    result_card,
    text="CURRENT MACHINE CONDITION",
    font=("Arial", 11, "bold"),
    fg=MUTED,
    bg=CARD
).pack()

status_icon = tk.Label(
    result_card,
    text="--",
    font=("Arial", 22, "bold"),
    fg=CYAN,
    bg=CARD
)

status_icon.pack(pady=5)

status_label = tk.Label(
    result_card,
    text="WAITING FOR READINGS",
    font=("Arial", 16, "bold"),
    fg=WHITE,
    bg=CARD
)

status_label.pack()


# ---------------- DASHBOARD COUNTERS ----------------

tk.Label(
    content_frame,
    text="DASHBOARD OVERVIEW",
    font=("Arial", 16, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w", padx=35, pady=(20, 10))

stats_frame = tk.Frame(content_frame, bg=BG)
stats_frame.pack(fill="x", padx=30, pady=10)

total_value = create_stat_card(
    stats_frame, "TOTAL READINGS", CYAN
)

normal_value = create_stat_card(
    stats_frame, "NORMAL", GREEN
)

maintenance_value = create_stat_card(
    stats_frame, "MAINTENANCE", RED
)


# ---------------- OTHER FEATURES ----------------

tk.Label(
    content_frame,
    text="PROJECT FEATURES",
    font=("Arial", 16, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w", padx=35, pady=(20, 10))

button_frame = tk.Frame(content_frame, bg=BG)
button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="VIEW SAVED RECORDS",
    command=view_records,
    font=("Arial", 10, "bold"),
    bg="#334155",
    fg=WHITE,
    padx=18,
    pady=12
).pack(side="left", padx=8)

tk.Button(
    button_frame,
    text="DASHBOARD SUMMARY",
    command=dashboard_summary,
    font=("Arial", 10, "bold"),
    bg="#334155",
    fg=WHITE,
    padx=18,
    pady=12
).pack(side="left", padx=8)


# ---------------- FOOTER ----------------

tk.Label(
    content_frame,
    text="SYSTEM STATUS: MONITORING",
    font=("Arial", 11, "bold"),
    fg=GREEN,
    bg=BG
).pack(pady=20)

tk.Label(
    content_frame,
    text="AI PREDICTIVE MAINTENANCE PROJECT DEMO",
    font=("Arial", 9),
    fg=MUTED,
    bg=BG
).pack(pady=15)


# ---------------- START APPLICATION ----------------

update_dashboard()

root.mainloop()
