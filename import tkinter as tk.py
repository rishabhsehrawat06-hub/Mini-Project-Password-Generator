import customtkinter as ctk
import random
import string
import pyperclip

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Stylish Password Generator")
app.geometry("650x560")
app.resizable(False, False)

length_value = ctk.IntVar(value=12)

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if any(ch.isupper() for ch in password):
        score += 1
    if any(ch.islower() for ch in password):
        score += 1
    if any(ch.isdigit() for ch in password):
        score += 1
    if any(ch in string.punctuation for ch in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    elif score == 5:
        return "Strong"
    else:
        return "Very Strong"

def generate_password():
    chars = ""

    if uppercase_var.get():
        chars += string.ascii_uppercase
    if lowercase_var.get():
        chars += string.ascii_lowercase
    if numbers_var.get():
        chars += string.digits
    if symbols_var.get():
        chars += string.punctuation

    if not chars:
        status_label.configure(text="Please select at least one option")
        return

    length = length_value.get()
    password = "".join(random.choice(chars) for _ in range(length))

    password_entry.delete(0, "end")
    password_entry.insert(0, password)

    strength = check_strength(password)
    strength_label.configure(text=f"Strength: {strength}")
    history_box.insert("end", password + "\n")
    status_label.configure(text="Password generated successfully")

def copy_password():
    password = password_entry.get()

    if password:
        pyperclip.copy(password)
        status_label.configure(text="Password copied to clipboard")
    else:
        status_label.configure(text="Generate a password first")

def change_mode():
    if mode_switch.get() == 1:
        ctk.set_appearance_mode("light")
    else:
        ctk.set_appearance_mode("dark")

def update_length(value):
    length_number_label.configure(text=f"Length: {int(value)}")

main_frame = ctk.CTkFrame(app, corner_radius=25)
main_frame.pack(padx=30, pady=30, fill="both", expand=True)

title_label = ctk.CTkLabel(
    main_frame,
    text="🔐 Stylish Password Generator",
    font=("Arial", 28, "bold")
)
title_label.pack(pady=(25, 5))

subtitle_label = ctk.CTkLabel(
    main_frame,
    text="Generate strong and secure passwords instantly",
    font=("Arial", 14)
)
subtitle_label.pack(pady=(0, 20))

password_entry = ctk.CTkEntry(
    main_frame,
    width=480,
    height=45,
    font=("Consolas", 18),
    justify="center",
    placeholder_text="Generated password will appear here"
)
password_entry.pack(pady=10)

strength_label = ctk.CTkLabel(
    main_frame,
    text="Strength: -",
    font=("Arial", 15, "bold")
)
strength_label.pack(pady=5)

length_number_label = ctk.CTkLabel(
    main_frame,
    text="Length: 12",
    font=("Arial", 14)
)
length_number_label.pack(pady=(15, 5))

length_slider = ctk.CTkSlider(
    main_frame,
    from_=4,
    to=32,
    number_of_steps=28,
    variable=length_value,
    command=update_length,
    width=400
)
length_slider.pack(pady=5)

options_frame = ctk.CTkFrame(main_frame, corner_radius=15)
options_frame.pack(pady=20, padx=20, fill="x")

uppercase_var = ctk.BooleanVar(value=True)
lowercase_var = ctk.BooleanVar(value=True)
numbers_var = ctk.BooleanVar(value=True)
symbols_var = ctk.BooleanVar(value=True)

ctk.CTkCheckBox(options_frame, text="Uppercase", variable=uppercase_var).grid(row=0, column=0, padx=25, pady=12)
ctk.CTkCheckBox(options_frame, text="Lowercase", variable=lowercase_var).grid(row=0, column=1, padx=25, pady=12)
ctk.CTkCheckBox(options_frame, text="Numbers", variable=numbers_var).grid(row=1, column=0, padx=25, pady=12)
ctk.CTkCheckBox(options_frame, text="Symbols", variable=symbols_var).grid(row=1, column=1, padx=25, pady=12)

button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
button_frame.pack(pady=10)

ctk.CTkButton(
    button_frame,
    text="Generate",
    width=170,
    height=42,
    font=("Arial", 15, "bold"),
    command=generate_password
).grid(row=0, column=0, padx=10)

ctk.CTkButton(
    button_frame,
    text="Copy",
    width=170,
    height=42,
    font=("Arial", 15, "bold"),
    command=copy_password
).grid(row=0, column=1, padx=10)

mode_switch = ctk.CTkSwitch(
    main_frame,
    text="Light Mode",
    command=change_mode
)
mode_switch.pack(pady=10)

status_label = ctk.CTkLabel(main_frame, text="", font=("Arial", 13))
status_label.pack(pady=5)

ctk.CTkLabel(main_frame, text="Password History", font=("Arial", 14, "bold")).pack(pady=(10, 5))

history_box = ctk.CTkTextbox(main_frame, width=480, height=90, font=("Consolas", 13))
history_box.pack(pady=(0, 20))

app.mainloop()