import tkinter as tk
from tkinter import messagebox
from config import PROMPT_TEXT
from biometrics.keystroke import KeystrokeRecorder
from auth import register as reg_module
from auth import login as login_module
from .components import (
    labeled_entry,
    styled_button,
    typing_area,
    title_label,
    BG_COLOR,
    CARD_BG,
    PRIMARY_COLOR,
    FONT_FAMILY,
)


class Card(tk.Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg=BG_COLOR)
        self.container = tk.Frame(self, bg=CARD_BG, bd=0)
        self.container.place(relx=0.5, rely=0.5, anchor='center')

    def add(self, widget, **pack_opts):
        widget.pack(in_=self.container, **pack_opts)


class HomeScreen(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        
        # Main centered container
        container = tk.Frame(self, bg=CARD_BG)
        container.place(relx=0.5, rely=0.5, anchor='center', width=450, height=200)
        container.pack_propagate(False)
        
        # Title
        title = title_label(container, 'Keystroke Biometric\nAuthentication')
        title.grid(row=0, column=0, columnspan=2, pady=(20, 20), padx=20, sticky='nsew')
        
        # Buttons frame
        btn_frame = tk.Frame(container, bg=CARD_BG)
        btn_frame.grid(row=1, column=0, columnspan=2, padx=20, pady=(0, 20), sticky='ew')
        btn_frame.columnconfigure(0, weight=1)
        btn_frame.columnconfigure(1, weight=1)
        
        btn_register = styled_button(btn_frame, 'Register', lambda: app.show(RegisterScreen), primary=True)
        btn_register.grid(row=0, column=0, sticky='ew', padx=(0, 8))
        
        btn_login = styled_button(btn_frame, 'Login', lambda: app.show(LoginScreen), primary=False)
        btn_login.grid(row=0, column=1, sticky='ew', padx=(8, 0))


class BaseAuthScreen(tk.Frame):
    def __init__(self, master, app, heading):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        self.recorder = KeystrokeRecorder()

        # Main centered container
        container = tk.Frame(self, bg=CARD_BG)
        container.place(relx=0.5, rely=0.5, anchor='center', width=520, height=420)
        container.pack_propagate(False)
        
        # Configure grid columns for alignment
        container.columnconfigure(0, weight=1)
        container.columnconfigure(1, weight=1)

        # Row 0: Heading
        h = title_label(container, heading)
        h.grid(row=0, column=0, columnspan=2, pady=(15, 15), padx=20, sticky='ew')

        # Row 1: Credentials section
        creds_frame = tk.Frame(container, bg=CARD_BG)
        creds_frame.grid(row=1, column=0, columnspan=2, padx=20, pady=(0, 12), sticky='ew')
        creds_frame.columnconfigure(0, weight=1)
        
        lbl_user = tk.Label(creds_frame, text='Username:', bg=CARD_BG, font=(FONT_FAMILY, 10), fg='#222')
        lbl_user.grid(row=0, column=0, sticky='w', pady=(0, 4))
        self.username = tk.Entry(creds_frame, font=(FONT_FAMILY, 10), bd=1, relief='solid')
        self.username.grid(row=1, column=0, sticky='ew', pady=(0, 10))
        
        lbl_pass = tk.Label(creds_frame, text='Password:', bg=CARD_BG, font=(FONT_FAMILY, 10), fg='#222')
        lbl_pass.grid(row=2, column=0, sticky='w', pady=(0, 4))
        self.password = tk.Entry(creds_frame, show='*', font=(FONT_FAMILY, 10), bd=1, relief='solid')
        self.password.grid(row=3, column=0, sticky='ew')

        # Row 2: Prompt section
        prompt_frame = tk.Frame(container, bg=CARD_BG)
        prompt_frame.grid(row=2, column=0, columnspan=2, padx=20, pady=(12, 8), sticky='ew')
        lbl_prompt = tk.Label(prompt_frame, text='Type the sentence below:', bg=CARD_BG, font=(FONT_FAMILY, 10, 'bold'), fg='#222')
        lbl_prompt.pack(anchor='w', pady=(0, 6))
        self.prompt_label = tk.Label(prompt_frame, text=PROMPT_TEXT, bg=CARD_BG, fg='#444', wraplength=450, font=(FONT_FAMILY, 10), justify='left')
        self.prompt_label.pack(anchor='w', fill='x')

        # Row 3: Textbox (fixed size)
        self.textbox = tk.Text(container, height=3, width=55, font=(FONT_FAMILY, 10), bd=1, relief='solid', wrap='word')
        self.textbox.grid(row=3, column=0, columnspan=2, padx=20, pady=(8, 12), sticky='ew')
        self.textbox.bind('<FocusIn>', lambda e: self.recorder.start())
        self.textbox.bind('<FocusOut>', lambda e: self.recorder.stop())

        # Row 4: Action buttons
        actions = tk.Frame(container, bg=CARD_BG)
        actions.grid(row=4, column=0, columnspan=2, padx=20, pady=(8, 15), sticky='ew')
        actions.columnconfigure(0, weight=1)
        actions.columnconfigure(1, weight=1)
        
        self.btn_action = styled_button(actions, 'Action', self.on_action, primary=True)
        self.btn_action.grid(row=0, column=0, sticky='ew', padx=(0, 8))
        btn_back = styled_button(actions, 'Back', lambda: app.show(HomeScreen), primary=False)
        btn_back.grid(row=0, column=1, sticky='ew', padx=(8, 0))

    def on_action(self):
        raise NotImplementedError()

    def _normalize(self, text):
        """Normalize text: strip, lowercase, collapse spaces."""
        return ' '.join(text.strip().lower().split())

    def _validate_inputs(self):
        user = self.username.get().strip()
        pw = self.password.get().strip()
        # Extract from Text widget without trailing newline
        typed = self.textbox.get('1.0', 'end-1c')
        if not user or not pw:
            messagebox.showerror('Validation Error', 'Username and password are required.')
            return None
        
        # Debug: print raw values
        print(f"Raw typed: {repr(typed)}")
        print(f"Raw prompt: {repr(PROMPT_TEXT)}")
        
        # Normalize both strings and compare
        typed_norm = self._normalize(typed)
        expected_norm = self._normalize(PROMPT_TEXT)
        
        # If PROMPT_TEXT contains a colon, also try comparing with just the sentence part
        if ':' in PROMPT_TEXT:
            # Extract sentence after the colon
            expected_sentence = PROMPT_TEXT.split(':', 1)[1].strip()
            expected_norm = self._normalize(expected_sentence)
        
        # Debug: print normalized values
        print(f"Normalized typed: {repr(typed_norm)}")
        print(f"Normalized expected: {repr(expected_norm)}")
        
        if typed_norm != expected_norm:
            messagebox.showwarning('Incorrect Sentence', 'Please type the sentence correctly.')
            return None
        # stop recorder and capture
        self.recorder.stop()
        features = self.recorder.get_feature_vector()
        if not features:
            messagebox.showerror('Capture Error', 'No keystrokes captured. Click the textbox and type the prompt.')
            return None
        return user, pw, features


class RegisterScreen(BaseAuthScreen):
    def __init__(self, master, app):
        super().__init__(master, app, 'Register')
        self.btn_action.config(text='Register', bg=PRIMARY_COLOR)

    def on_action(self):
        vals = self._validate_inputs()
        if vals is None:
            return
        username, password, features = vals
        success, msg = reg_module.register_user(username, password, features)
        if success:
            messagebox.showinfo('Registration Successful ✅', msg)
            self.recorder.reset()
            self.textbox.delete('1.0', 'end')
            self.username.delete(0, 'end')
            self.password.delete(0, 'end')
            self.app.show(HomeScreen)
        else:
            messagebox.showerror('Registration Failed ❌', msg)


class LoginScreen(BaseAuthScreen):
    def __init__(self, master, app):
        super().__init__(master, app, 'Login')
        self.btn_action.config(text='Login', bg=PRIMARY_COLOR)

    def on_action(self):
        vals = self._validate_inputs()
        if vals is None:
            return
        username, password, features = vals
        success, msg = login_module.login_user(username, password, features)
        if success:
            messagebox.showinfo('Access Granted ✅', msg)
            self.recorder.reset()
            self.textbox.delete('1.0', 'end')
            self.username.delete(0, 'end')
            self.password.delete(0, 'end')
            self.app.show(HomeScreen)
        else:
            messagebox.showerror('Access Denied ❌', msg)
