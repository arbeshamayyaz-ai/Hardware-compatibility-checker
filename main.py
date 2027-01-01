import os
import sys
import customtkinter as ctk
from PIL import Image
from tkinter import messagebox

from modules.cable_manager import get_cable_names
from modules.port_manager import get_port_names
from modules.compatibility import get_compatibility_details


# ==============================
# THEME SETTINGS
# ==============================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
icon_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets",
 "HardwareCompatibilityChecker_Clear (1).ico"
)

app.iconbitmap(icon_path)
app.title("Hardware Compatibility Checker")
app.geometry("1000x650")
app.minsize(750, 500)
app.configure(fg_color="#0B1120")

# COLORS
BG = "#0B1120"
SIDEBAR = "#111C30"
CARD = "#17243A"
BLUE = "#2563EB"
CYAN = "#38BDF8"
WHITE = "#F8FAFC"
MUTED = "#94A3B8"


# ==============================
# MAIN WINDOW LAYOUT
# ==============================

app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)


# ==============================
# LEFT SIDEBAR
# ==============================

sidebar = ctk.CTkFrame(
    app,
    width=210,
    corner_radius=0,
    fg_color=SIDEBAR
)

sidebar.grid(
    row=0,
    column=0,
    sticky="nsew"
)

sidebar.grid_propagate(False)

logo = ctk.CTkLabel(
    sidebar,
    text="HARDWARE\nCHECKER",
    font=("Arial", 23, "bold"),
    text_color=CYAN
)
logo.pack(pady=(35, 10))

side_subtitle = ctk.CTkLabel(
    sidebar,
    text="DESKTOP APPLICATION",
    font=("Arial", 10, "bold"),
    text_color=MUTED
)
side_subtitle.pack(pady=(0, 35))

side_heading = ctk.CTkLabel(
    sidebar,
    text="MAIN MENU",
    font=("Arial", 12, "bold"),
    text_color=MUTED
)
side_heading.pack(anchor="w", padx=20, pady=10)
# APP LOGO
logo_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets",
    "HardwareCompatibilityChecker_Clear (1).ico"
)

logo_picture = Image.open(logo_path).convert("RGBA")

logo_image = ctk.CTkImage(
    light_image=logo_picture,
    dark_image=logo_picture,
    size=(110, 110)
)

logo_label = ctk.CTkLabel(
    sidebar,
    text="",
    image=logo_image
)
logo_label.pack(pady=(20, 5))
# APP LOGO
logo_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets",
    "HardwareCompatibilityChecker_Clear (1).ico"
)
logo_picture = Image.open(logo_path)

logo_image = ctk.CTkImage(
    light_image=logo_picture,
    dark_image=logo_picture,
    size=(105, 105)
)

logo_label = ctk.CTkLabel(
    sidebar,
    text="",
    image=logo_image
)
logo_label.pack(pady=(20, 5))

app_name = ctk.CTkLabel(
    sidebar,
    text="HARDWARE\nCOMPATIBILITY",
    font=("Arial", 15, "bold"),
    text_color="#38BDF8"
)
app_name.pack(pady=(0, 15))
dashboard_item = ctk.CTkLabel(
    sidebar,
    text="▣   Dashboard",
    font=("Arial", 15, "bold"),
    text_color=WHITE,
    fg_color="#203B69",
    corner_radius=8,
    height=42
)
dashboard_item.pack(fill="x", padx=14, pady=5)

sidebar_info = ctk.CTkLabel(
    sidebar,
    text="Check cables,\nports and connection\ncompatibility.",
    font=("Arial", 12),
    text_color=MUTED,
    justify="left"
)
sidebar_info.pack(anchor="w", padx=20, pady=25)

side_footer = ctk.CTkLabel(
    sidebar,
    text="VERSION 1.0\nSTATUS: READY",
    font=("Arial", 11, "bold"),
    text_color=CYAN
)
side_footer.pack(side="bottom", pady=25)


# ==============================
# SCROLLABLE MAIN CONTENT
# ==============================

content = ctk.CTkScrollableFrame(
    app,
    fg_color=BG,
    corner_radius=0,
    scrollbar_button_color=BLUE,
    scrollbar_button_hover_color="#1D4ED8"
)

content.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=20,
    pady=10
)

content.grid_columnconfigure(0, weight=1)


# ==============================
# HEADER
# ==============================

header = ctk.CTkLabel(
    content,
    text="Dashboard Overview",
    font=("Arial", 29, "bold"),
    text_color=WHITE
)
header.grid(
    row=0,
    column=0,
    sticky="w",
    pady=(10, 5)
)

header_subtitle = ctk.CTkLabel(
    content,
    text="Check whether your hardware connections are compatible.",
    font=("Arial", 13),
    text_color=MUTED
)
header_subtitle.grid(
    row=1,
    column=0,
    sticky="w",
    pady=(0, 12)
)


# ==============================
# CONNECTION CONFIGURATION
# ==============================

selection_card = ctk.CTkFrame(
    content,
    fg_color=CARD,
    corner_radius=18,
    border_width=1,
    border_color="#263B5A"
)

selection_card.grid(
    row=2,
    column=0,
    sticky="ew",
    pady=8
)

selection_card.grid_columnconfigure(0, weight=1)

selection_title = ctk.CTkLabel(
    selection_card,
    text="CONNECTION CONFIGURATION",
    font=("Arial", 17, "bold"),
    text_color=CYAN
)
selection_title.pack(
    anchor="w",
    padx=22,
    pady=(15, 10)
)

cable_label = ctk.CTkLabel(
    selection_card,
    text="SELECT CABLE",
    font=("Arial", 13, "bold"),
    text_color=WHITE
)
cable_label.pack(
    anchor="w",
    padx=22,
    pady=(3, 6)
)

cable_menu = ctk.CTkComboBox(
    selection_card,
    values=get_cable_names(),
    width=420,
    height=42,
    font=("Arial", 14),
    corner_radius=9,
    border_color=BLUE,
    button_color=BLUE,
    button_hover_color="#1D4ED8"
)
cable_menu.pack(
    anchor="w",
    padx=22,
    pady=(0, 12)
)

port_label = ctk.CTkLabel(
    selection_card,
    text="SELECT PORT",
    font=("Arial", 13, "bold"),
    text_color=WHITE
)
port_label.pack(
    anchor="w",
    padx=22,
    pady=(0, 6)
)

port_menu = ctk.CTkComboBox(
    selection_card,
    values=get_port_names(),
    width=420,
    height=42,
    font=("Arial", 14),
    corner_radius=9,
    border_color=BLUE,
    button_color=BLUE,
    button_hover_color="#1D4ED8"
)
port_menu.pack(
    anchor="w",
    padx=22,
    pady=(0, 18)
)


# ==============================
# COMPATIBILITY REPORT
# ==============================

result_card = ctk.CTkFrame(
    content,
    fg_color=CARD,
    corner_radius=18,
    border_width=1,
    border_color="#263B5A"
)

result_card.grid(
    row=3,
    column=0,
    sticky="ew",
    pady=8
)

result_card.grid_columnconfigure(0, weight=1)

result_heading = ctk.CTkLabel(
    result_card,
    text="COMPATIBILITY REPORT",
    font=("Arial", 18, "bold"),
    text_color=CYAN
)
result_heading.pack(
    anchor="w",
    padx=22,
    pady=(15, 8)
)

status_label = ctk.CTkLabel(
    result_card,
    text="WAITING FOR TEST",
    font=("Arial", 17, "bold"),
    text_color=MUTED
)
status_label.pack(
    anchor="w",
    padx=22,
    pady=6
)

result_label = ctk.CTkTextbox(
    result_card,
    height=170,
    font=("Arial", 13),
    text_color=WHITE,
    wrap="word",
    activate_scrollbars=True
)

result_label.pack(
    fill="x",
    expand=True,
    padx=22,
    pady=(5, 18)
)

result_label.insert(
    "1.0",
    "Select a cable and port to view the compatibility report."
)

result_label.configure(state="disabled")


# ==============================
# CHECK COMPATIBILITY FUNCTION
# ==============================

def check_result():

    cable = cable_menu.get()
    port = port_menu.get()

    if not cable or not port:
        messagebox.showwarning(
            "Selection Required",
            "Please select both cable and port."
        )
        return

    try:
        details = get_compatibility_details(cable, port)

        status = details["status"]

        if status == "Not Compatible":
            status_color = "#F87171"
        else:
            status_color = CYAN

        status_label.configure(
            text=status.upper(),
            text_color=status_color
        )

        result_text = (
            f"Cable: {cable}\n"
            f"Port: {port}\n\n"
            f"Connector Match: {details['connector_match']}\n\n"
            f"Data Transfer:\n{details['data_transfer']}\n\n"
            f"Video Support:\n{details['video_support']}\n\n"
            f"Power Delivery:\n{details['power_delivery']}"
        )

        result_label.configure(state="normal")
        result_label.delete("1.0", "end")
        result_label.insert("1.0", result_text)
        result_label.configure(state="disabled")

        result_label.yview_moveto(0)

    except Exception as error:
        messagebox.showerror(
            "Application Error",
            str(error)
        )


# ==============================
# CLEAR / RESET FUNCTION
# ==============================

def clear_fields():

    cable_menu.set("")
    port_menu.set("")

    status_label.configure(
        text="WAITING FOR TEST",
        text_color=MUTED
    )

    result_label.configure(state="normal")

    result_label.delete("1.0", "end")

    result_label.insert(
        "1.0",
        "Select a cable and port to view the compatibility report."
    )

    result_label.configure(state="disabled")
    result_label.yview_moveto(0)


# ==============================
# BUTTON AREA
# ==============================

button_frame = ctk.CTkFrame(
    content,
    fg_color="transparent"
)

button_frame.grid(
    row=4,
    column=0,
    sticky="w",
    pady=12
)

check_button = ctk.CTkButton(
    button_frame,
    text="CHECK COMPATIBILITY",
    width=230,
    height=48,
    font=("Arial", 14, "bold"),
    corner_radius=10,
    fg_color=BLUE,
    hover_color="#1D4ED8",
    command=check_result
)

check_button.pack(
    side="left",
    padx=(0, 12)
)

clear_button = ctk.CTkButton(
    button_frame,
    text="CLEAR / RESET",
    width=170,
    height=48,
    font=("Arial", 14, "bold"),
    corner_radius=10,
    fg_color="#334155",
    hover_color="#475569",
    command=clear_fields
)

clear_button.pack(side="left")


# ==============================
# FOOTER
# ==============================

footer = ctk.CTkLabel(
    content,
    text="Hardware Compatibility Checker | Version 1.0",
    font=("Arial", 11),
    text_color=MUTED
)

footer.grid(
    row=5,
    column=0,
    sticky="w",
    pady=15
)


# ==============================
# START APPLICATION
# ==============================

app.mainloop()
