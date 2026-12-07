"""
Credits, creators etc.
"""
import tkinter
import tkinterweb
import webbrowser
import json

def open_link(url):
    webbrowser.open(url)
with open("extra_scripts/know_more.html", "r", encoding="utf-8") as f:
    html = f.read()
def make_know_window(root, color_scheme_file, dark):
    global html
    with open(color_scheme_file, "r", encoding="utf-8") as f:
        color_scheme = json.load(f)
    print(color_scheme)
    if dark.lower() == "true":
        background_color = color_scheme["CTkToplevel"]["fg_color"][1]
    else:
        background_color = color_scheme["CTkToplevel"]["fg_color"][0]
    text_color = color_scheme["CTkLabel"]["text_color"][1]
    know_window = tkinter.Toplevel(root)
    know_window.iconbitmap("assets/pictures/icon.ico")
    know_window.title("Know More")
    know_window.geometry("400x295")
    know_window.resizable(False, False)
    html = html.replace(
        "</head>",
        f"""
        <style>
        body{{
        background-color: {background_color};
        color: {text_color};
        }}
        </style>
        </head>
        """
    )
    webframe = tkinterweb.HtmlFrame(know_window,on_link_click=open_link)
    webframe.pack(fill="both", expand=True)
    webframe.load_html(html)