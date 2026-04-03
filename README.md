# Behavioral Biometric Authentication System (Keystroke Dynamics)

This project implements a GUI-based authentication prototype combining password and keystroke dynamics.

Run:

```bash
pip install -r requirements.txt
python main.py
```

Notes:
- Uses Fernet (AES) to encrypt stored biometric templates.
- Keystroke capture is recorded via Tkinter key press/release bindings.
- Tuning: adjust `config.py` thresholds and vector length.
