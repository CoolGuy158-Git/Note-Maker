import tkinter
import json

from sympy.codegen.ast import continue_


def make_simple_save(parent_root, color_scheme_file, dark):
    with open(color_scheme_file, "r", encoding="utf-8") as f:
        color_scheme = json.load(f)
    print(color_scheme)
    if dark.lower() == "true":
        background_color = color_scheme["CTkToplevel"]["fg_color"][1]
    else:
        background_color = color_scheme["CTkToplevel"]["fg_color"][0]
    app = tkinter.Toplevel(parent_root)
    app.configure(bg=background_color, relief="raised", borderwidth=10)
    app.title("Simple Save")
    app.resizable(False, False)
    app.geometry("300x90")

    label = tkinter.Label(app, text="Select Extension: (.txt, .docx)", bg="black", fg="white", relief="sunken",borderwidth=5)
    label.pack(side="top")

    entry = tkinter.Entry(app, bg="black", fg="white", relief="sunken",borderwidth=5)
    entry.insert(0, ".txt")
    entry.pack(fill="x", padx=10, pady=10)
    entry.pack(fill="x", padx=10, pady=10)
    selected_extension = None
    def return_get_entry(event): # Editor warns me if I don't add event for some reason
        nonlocal selected_extension
        selected_extension = entry.get()
        app.destroy()
    app.bind("<Return>", return_get_entry)
    app.wait_window()
    return selected_extension