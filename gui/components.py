import tkinter as tk

PRIMARY_COLOR = '#4a90e2'
BG_COLOR = '#f5f5f5'
CARD_BG = '#ffffff'
FONT_FAMILY = 'Segoe UI'

def title_label(parent, text):
    return tk.Label(parent, text=text, font=(FONT_FAMILY, 18, 'bold'), bg=CARD_BG, fg='#222')

def labeled_entry(parent, label_text, show=None):
    frame = tk.Frame(parent, bg=CARD_BG)
    label = tk.Label(frame, text=label_text, font=(FONT_FAMILY, 11), bg=CARD_BG)
    label.grid(row=0, column=0, sticky='w')
    entry = tk.Entry(frame, show=show, font=(FONT_FAMILY, 11), bd=1, relief='solid')
    entry.grid(row=1, column=0, sticky='we', pady=(6, 0))
    frame.columnconfigure(0, weight=1)
    return frame, entry

def styled_button(parent, text, cmd, primary=True):
    bg = PRIMARY_COLOR if primary else '#888'
    btn = tk.Button(parent, text=text, command=cmd, bg=bg, fg='white', activebackground='#357ab8', bd=0,
                    font=(FONT_FAMILY, 11), padx=12, pady=8)
    return btn

def typing_area(parent):
    txt = tk.Text(parent, height=4, font=(FONT_FAMILY, 11), bd=1, relief='solid', wrap='word')
    return txt

