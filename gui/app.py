import tkinter as tk
from .screens import HomeScreen
from .components import BG_COLOR, FONT_FAMILY


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Keystroke Biometric Authentication')
        width, height = 600, 480
        # center window
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = (screen_w - width) // 2
        y = (screen_h - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)
        # global font
        self.root.option_add('*Font', (FONT_FAMILY, 11))
        self.current = None

    def show(self, frame_class, *args, **kwargs):
        if self.current is not None:
            self.current.destroy()
        self.current = frame_class(self.root, self, *args, **kwargs)
        self.current.pack(fill='both', expand=True)

    def run(self):
        self.show(HomeScreen)
        self.root.mainloop()
