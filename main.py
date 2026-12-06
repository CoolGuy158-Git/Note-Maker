"""
Main
"""

print("App starting...")
import customtkinter
import tkinter.filedialog
from notes_gen.bullets_gen import generate_bullets, get_meaning
from notes_gen.subject_class import pick_subject
from extra_scripts.know_more import make_know_window

settings = {}
with open("core/settings.nm", encoding="utf-8") as f:
    for line in f:
        key, value = line.strip().split(" = ")
        settings[key] = value
print()
print("Configurations:")
print(f"Theme: {settings["theme"]}")
print(f"Dark Mode: {settings["dark_mode"]}")
print(f"App transparency: {settings["windows_alpha"]}")
print(f"Curves: {settings['border_width']}")
print()

print("Setting up GUI...")
if settings["dark_mode"].lower() == "true":
    customtkinter.set_appearance_mode("Dark")
else:
    customtkinter.set_appearance_mode("Light")
customtkinter.set_default_color_theme(settings["theme"])
print("Rendering GUI...")
root = customtkinter.CTk()
root.attributes("-alpha", settings["windows_alpha"])
root.geometry("500x600")
root.title("NoteMaker")
def toggle_edit_on_or_off_edit():
    global output_frame_enabled
    if output_frame_enabled:
        output.configure(state="disabled")
        output_frame_enabled = False
        print("Edit mode off")
    else:
        output.configure(state="normal")
        output_frame_enabled = True
        print("Edit mode on")
def open_file():
    file = tkinter.filedialog.askopenfilename()
    if file.endswith(".txt"): # TODO: Support other file formats such as docx or pdf
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
            input_text_box.delete(1.0, "end")
            input_text_box.insert(1.0, content)
    else:
        print("File type not supported.")

def copy():
    text = output.get("1.0", "end-1c")
    root.clipboard_clear()
    root.clipboard_append(text)
menu_bar = customtkinter.CTkFrame(root)
menu_bar.pack(fill="x", padx=20, pady=(20, 10))

button_frame = customtkinter.CTkFrame(menu_bar, fg_color="transparent")
button_frame.pack(anchor="center")

edit_btn = customtkinter.CTkButton(button_frame, text="Edit", command=toggle_edit_on_or_off_edit, width=40)
edit_btn.pack(side="left", padx=5)

open_btn = customtkinter.CTkButton(button_frame, text="Load", command=open_file, width=40)
open_btn.pack(side="left", padx=5)

know_more_btn = customtkinter.CTkButton(button_frame, text="Know More", command=lambda: make_know_window(root), width=40)
know_more_btn.pack(side="left", padx=5)

copy_btn = customtkinter.CTkButton(button_frame, text="Copy", command=copy, width=40)
copy_btn.pack(side="left", padx=5)

input_text_box = customtkinter.CTkTextbox(root, border_width=int(settings["border_width"]))
input_text_box.pack(fill="x", padx=20, pady=(20, 10))
output_frame = customtkinter.CTkFrame(root,border_width=int(settings["border_width"]))
output_frame.pack(fill="both", expand=True, padx=20, pady=(10, 20))
output = customtkinter.CTkTextbox(output_frame, bg_color="gray")
output.pack(fill="both", expand=True, padx=10, pady=10)
output.configure(state="disabled")
output_frame_enabled = False

def get_answer():
    print("Making answer...")
    global output_frame_enabled
    phar = input_text_box.get("1.0", "end").replace("\n", " ")
    meanings = get_meaning(phar)
    output.tag_config("subject", foreground="#E9AD68")
    output.tag_config("notes", foreground="white")
    output_text_bullet = generate_bullets(meanings,divider=settings["divider"], starter=settings["starter"])
    output_text_subject = pick_subject(output_text_bullet)
    print(f"Subject identified: {output_text_subject}")
    output.configure(state="normal")
    output_frame_enabled = True
    output.delete("1.0", "end")
    output.insert("end", output_text_subject + "\n\n", "subject")
    output.insert("end", output_text_bullet, "notes")
    output.configure(state="disabled")
    output_frame_enabled = False
    print(f"Output: {output_text_bullet}\n")
root.bind("<Double-Return>", lambda event: get_answer())
root.mainloop()