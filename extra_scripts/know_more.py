"""
Credits, creators etc.
"""
import tkinter
import tkinterweb
import webbrowser

def open_link(url):
    webbrowser.open(url)
with open("extra_scripts/know_more.html", "r", encoding="utf-8") as f:
    html = f.read()
def make_know_window(root):
    know_window = tkinter.Toplevel(root)
    know_window.title("Know More")
    know_window.geometry("400x265")
    know_window.resizable(False, False)
    webframe = tkinterweb.HtmlFrame(know_window,on_link_click=open_link)
    webframe.pack(fill="both", expand=True)
    webframe.load_html(html)