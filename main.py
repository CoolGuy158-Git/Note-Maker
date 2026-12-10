"""
Main
"""

print("App starting...")
import customtkinter
import tkinter.filedialog
import tkinter.messagebox
from notes_gen.bullets_gen import generate_bullets, get_meaning
from notes_gen.subject_class import pick_subject
from extra_scripts.know_more import make_know_window
import datetime
import os
import docx
from extra_scripts import simple_save
import re

settings = {}
saved_file = False
with open("core/settings.nm", encoding="utf-8") as f:
    for line in f:
        key, value = line.strip().split(" = ")
        settings[key] = value
with open("core/version.nm", encoding="utf-8") as f:
    version = f.readline().strip()
if settings["use_google_tts"].lower() == "true":
    import gtts
    import pygame
print(f"Notemaker version: {version}") # TODO: Go online and ask github repo for official current version. If higher yea warn user, if not just assume the thing the user is using is beta
print()
print("Configurations:")
print(settings)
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
if os.path.exists("assets/pictures/icon.ico"): # Do a check if the file exists, if no just use default ctk icon
    root.iconbitmap("assets/pictures/icon.ico")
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
use_markov = False # Set markov to off

def open_file():
    file = tkinter.filedialog.askopenfilename()
    if file.endswith(".txt"): # TODO: Support other file formats
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
            input_text_box.delete(1.0, "end")
            input_text_box.insert(1.0, content)
    elif file.endswith(".docx"):
        doc = docx.Document(file)
        content = ""
        for p in doc.paragraphs:
            content += p.text + "\n"
        input_text_box.delete(1.0, "end")
        input_text_box.insert(1.0, content)
    elif file.endswith(".md"):
        important_contents = ""
        with open(file, "r", encoding="utf-8") as f: # Luckily Markdown is a text file so we can just open it like this
            content = f.read()
        for linya in content.splitlines():
            if not linya.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")): # Ignore headings
                important_contents += re.sub(r"[^a-zA-Z0-9\s?.!,]", "", linya) + "\n"
        input_text_box.delete(1.0, "end")
        input_text_box.insert(1.0, important_contents)
    else:
        print("File type not supported.")

def copy():
    text = output.get("1.0", "end-1c")
    root.clipboard_clear()
    root.clipboard_append(text)

def save(): # TODO: Make it be able to export as a custom flashcards some day and even be able to open it
    global saved_file
    text = output.get("1.0", "end-1c")
    name = "NoteMakerNotes_" + datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    file_save_as = simple_save.make_simple_save(root, settings["theme"], settings["dark_mode"])
    # By default, save it in a txt format
    if file_save_as: # TODO: Make it support other file formats, eg. PDF and MD
        if file_save_as.endswith(".docx"):
            document = docx.Document()
            document.add_heading(text.split()[0], level=1)
            document.add_paragraph(text.partition("\n")[2])
            paragraph = document.add_paragraph()
            run = paragraph.add_run("\n\n\n=Made using NoteMaker: https://coolguy158.itch.io/note-maker=")
            run.italic = True
            document.save(f"notes/{name}.docx")
            print(f"Saving file as: notes/{name}.docx")
            tkinter.messagebox.showinfo("Saved", "Saved as " + name + ".docx")
            saved_file = True
        else:
            print(f"Saving file as: notes/{name}.txt")

            with open("notes/" + name + ".txt", "w", encoding="utf-8") as f:
                f.write(text + "\n\n =Made using NoteMaker: https://coolguy158.itch.io/note-maker=")
            tkinter.messagebox.showinfo("Save", "Saved as: " + f"notes/{name}")
            saved_file = True
    else:
        print("Cancelling 'SAVE' operation.")

def open_settings(): # TODO: Add an actual GUI for this
    os.startfile(os.path.abspath("core/settings.nm"))
menu_bar = customtkinter.CTkFrame(root)
menu_bar.pack(fill="x", padx=20, pady=(20, 10))

button_frame = customtkinter.CTkFrame(menu_bar, fg_color="transparent")
button_frame.pack(anchor="center")

edit_btn = customtkinter.CTkButton(button_frame, text="Edit", command=toggle_edit_on_or_off_edit, width=40, font=("Arial", 10))
edit_btn.pack(side="left", padx=5)

open_btn = customtkinter.CTkButton(button_frame, text="Load", command=open_file, width=40, font=("Arial", 10))
open_btn.pack(side="left", padx=5)

copy_btn = customtkinter.CTkButton(button_frame, text="Copy", command=copy, width=40, font=("Arial", 10))
copy_btn.pack(side="left", padx=5)

save_btn = customtkinter.CTkButton(button_frame, text="Save", command=save, width=40, font=("Arial", 10))
save_btn.pack(side="left", padx=5)

if settings["markov_button"].lower() == "true":
    toggle_markov = customtkinter.CTkButton(button_frame, text="Markov|X", width=40, font=("Arial", 10))
    toggle_markov.pack(side="left", padx=5)
already_enabled_once = False
def toggle_markov_use():
    global use_markov, already_enabled_once
    if use_markov:
        use_markov = False
        toggle_markov.configure(text="Markov|X")
        print("Markov off")
    else:
        if not already_enabled_once: # Ask the user for confirmation beforehand
            if tkinter.messagebox.askyesno("Markov chain", "Enable Markov chain?\nIf unsure, read:\nMARKOV_CHAIN.md"):
                use_markov = True
                already_enabled_once = True
                toggle_markov.configure(text="Markov|O")
                print("Markov on")
        else:
            use_markov = True
            already_enabled_once = True
            toggle_markov.configure(text="Markov|O")
            print("Markov on")
if settings["markov_button"].lower() == "true":
    toggle_markov.configure(command=toggle_markov_use)
know_more_btn = customtkinter.CTkButton(button_frame, text="Know More", command=lambda: make_know_window(root, color_scheme_file=settings["theme"], dark=settings["dark_mode"]), width=40, font=("Arial", 10))
know_more_btn.pack(side="left", padx=5)

settings_btn = customtkinter.CTkButton(button_frame, text="Settings", command=open_settings, width=40, font=("Arial", 10))
settings_btn.pack(side="left", padx=5)

if settings["use_google_tts"].lower() == "true":
    def read():
        try:
            text = output.get("1.0", "end-1c")
            speech = gtts.gTTS(text, lang="en")
            speech.save("temp/read.mp3")
            pygame.mixer.init()
            pygame.mixer.music.load("temp/read.mp3")
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                root.update()
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except Exception as e:
            tkinter.messagebox.showerror("Error", f"Unknown error: {e}")
    read_btn = customtkinter.CTkButton(button_frame, text="Read Aloud", command=read, width=40, font=("Arial", 8))
    read_btn.pack(side="left", padx=5)

input_text_box = customtkinter.CTkTextbox(root, border_width=int(settings["border_width"]))
input_text_box.pack(fill="x", padx=20, pady=(20, 10))
output_frame = customtkinter.CTkFrame(root,border_width=int(settings["border_width"]))
output_frame.pack(fill="both", expand=True, padx=20, pady=(10, 20))
output = customtkinter.CTkTextbox(output_frame, bg_color="gray")
output.pack(fill="both", expand=True, padx=10, pady=10)
output.configure(state="disabled")
output_frame_enabled = False

def get_answer():
    global saved_file
    print("Making answer...")
    global output_frame_enabled
    phar = " ".join(input_text_box.get("1.0", "end-1c").split())
    remove_non_spcific = False
    if (settings["remove_nonspecific"]).lower() == "true":
        remove_non_spcific = True
    meanings = get_meaning(phar, discard_percentage=float(settings["discard_percentage"]), remove_nonspecific=remove_non_spcific, use_markov=use_markov)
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
    saved_file = False
def on_closing():
    print("Closing root...")
    close = True
    if not saved_file:
        if not tkinter.messagebox.askyesno("Exit", "You have some unsaved notes. Are you sure you want to exit?"):
            close = False
    if close:
        print("Removing temp files...")
        if os.path.exists("temp/read.mp3"):
            try:
                os.remove("temp/read.mp3")
            except Exception as e:
                print(f"FAIL: Unable to remove temp file: {e}")
        print("Done!")
        root.destroy()
root.protocol("WM_DELETE_WINDOW", on_closing)
root.bind("<Double-Return>", lambda event: get_answer())
root.mainloop()