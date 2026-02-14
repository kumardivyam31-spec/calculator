import tkinter as tk
from tkinter import messagebox


# ---------- Functions ----------
def press(value):
    display.set(display.get() + str(value))


def clear():
    display.set("")


def backspace():
    display.set(display.get()[:-1])


def calculate():
    try:
        result = eval(display.get())
        display.set(str(result))
    except:
        messagebox.showerror("Error", "Invalid Expression")
        display.set("")


# ---------- Window ----------
root = tk.Tk()
root.title("Responsive Calculator")
root.geometry("600x400")      # Default size
root.minsize(300, 350)        # Minimum resize limit
root.config(bg="#1e1e1e")


# ---------- Display ----------
display = tk.StringVar()

entry = tk.Entry(
    root,
    textvariable=display,
    font=("Segoe UI", 20, "bold"),
    bd=0,
    bg="#121212",
    fg="white",
    justify="right",
    insertbackground="white"
)
entry.pack(fill=tk.BOTH, ipadx=10, ipady=15, padx=10, pady=10)


# ---------- Button Frame ----------
btn_frame = tk.Frame(root, bg="#1e1e1e")
btn_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)


# ---------- Button Creator ----------
def create_button(text, row, col, cmd, bg="#2d2d2d"):
    btn = tk.Button(
        btn_frame,
        text=text,
        command=cmd,
        font=("Segoe UI", 14, "bold"),
        bg=bg,
        fg="white",
        bd=0,
        activebackground="#444",
        activeforeground="white"
    )
    btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)


# ---------- Buttons Layout ----------
buttons = [
    ("C", clear, "#d32f2f"), ("⌫", backspace, "#616161"), ("/", lambda: press("/"), "#ff9800"), ("*", lambda: press("*"), "#ff9800"),
    ("7", lambda: press("7")), ("8", lambda: press("8")), ("9", lambda: press("9")), ("-", lambda: press("-"), "#ff9800"),
    ("4", lambda: press("4")), ("5", lambda: press("5")), ("6", lambda: press("6")), ("+", lambda: press("+"), "#ff9800"),
    ("1", lambda: press("1")), ("2", lambda: press("2")), ("3", lambda: press("3")), ("=", calculate, "#4CAF50"),
    ("0", lambda: press("0")), (".", lambda: press(".")),
]

row = 0
col = 0

for item in buttons:
    if len(item) == 3:
        text, cmd, color = item
        create_button(text, row, col, cmd, color)
    else:
        text, cmd = item
        create_button(text, row, col, cmd)

    col += 1
    if col > 3:
        col = 0
        row += 1


# ---------- Make Layout Fully Responsive ----------
for i in range(5):
    btn_frame.rowconfigure(i, weight=1)

for j in range(4):
    btn_frame.columnconfigure(j, weight=1)


# ---------- Run ----------
root.mainloop()
