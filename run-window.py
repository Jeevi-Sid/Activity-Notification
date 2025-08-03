import subprocess
import os

# Get absolute path to reminder.py
script_path = os.path.abspath("reminder.py")

# Create new small Command Prompt window (80x25)
subprocess.Popen(
    f'start "Reminder Window" /MIN cmd /k "mode con: cols=50 lines=20 && python \"{script_path}\""',
    shell=True
)
