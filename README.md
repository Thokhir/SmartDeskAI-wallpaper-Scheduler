# 🧠 SmartDeskAI — Your Intelligent Desktop Scheduler

> 💡 A voice-enabled, AI-powered personal assistant that lives *right on your desktop*.  
> SmartDeskAI updates your wallpaper with your daily tasks, listens to your voice,  
> and sends smart reminders — all while running quietly in the background.

---

## 🧭 Quick Navigation
- [✨ Overview](#-overview)
- [📁 Project Structure](#-project-structure)
- [💻 Windows Users (No Python Needed)](#-windows-users-no-python-needed)
- [👨‍💻 Developers (Python / VS Code)](#-developers-python--vs-code)
- [🐳 Docker Setup (Optional)](#-docker-setup-optional)
- [🧠 Features](#-features)
- [🧰 Tech Stack](#-tech-stack)
- [📜 License](#-license)
- [💬 Contributing](#-contributing)
- [❤️ Credits](#-credits)

---

## ✨ Overview

SmartDeskAI turns your Windows desktop into a **smart productivity hub**:
- 🎙️ Understands **voice commands** (no PyAudio required)
- 🗓️ Displays your **daily tasks directly on your wallpaper**
- 🔔 Sends **real-time reminders and notifications**
- 🖱️ Offers a **tray chatbot** for quick control
- 🪄 Runs automatically in the background at startup

---

## 📁 Project Structure

```bash
SmartDeskAI/
├── dist/                # Compiled executable (for Windows users)
│   └── SmartDeskAI.exe
│
├── source/              # Full editable Python source code (for developers)
│   ├── main.py
│   ├── tray_app.py
│   ├── Schedule.py
│   ├── scheduler_ai.py
│   ├── wallpaper_generator.py
│   ├── file_watcher.py
│   ├── assets/
│   │   ├── background.jpg
│   │   └── arial.ttf
│   └── output/
│       └── wallpaper.jpg
│
├── Dockerfile           # Optional: build or run inside Docker
├── requirements.txt     # Developer dependencies
└── README.md            # This file

💻 Windows Users (No Python Needed)

If you just want to use SmartDeskAI — no coding required — follow these simple steps 👇

🪄 Step 1 — Download

Go to the Releases
 page.

Download the ZIP or SmartDeskAI.exe from the dist folder.

⚙️ Step 2 — Run the App

Double-click SmartDeskAI.exe.

Wait a few seconds for initialization.

You’ll see:

🧠 A tray icon appear in the Windows taskbar

🖼️ Wallpaper auto-update with today’s schedule

🎤 Voice commands and chatbot ready to use

🔁 Step 3 — Auto-Start on Login

To have SmartDeskAI launch every time Windows starts:

Create a new file called SmartDeskAI.vbs with this code:

Set WshShell = CreateObject("WScript.Shell")
WshShell.Run """C:\Program Files\SmartDeskAI\SmartDeskAI.exe""", 0, False

 or
  
 Update the SmartDeskAI.vbs file with your path 

(Adjust the path if your EXE is elsewhere.)

Copy that .vbs file to your Startup folder:

C:\Users\<YourUser>\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup


✅ Now SmartDeskAI will start silently at every login.

🎙️ Voice Command Examples
| Component                           | Purpose               |
| ----------------------------------- | --------------------- |
| **Python 3.14**                     | Core language         |
| **Tkinter + PyStray**               | GUI & system tray     |
| **Pillow (PIL)**                    | Wallpaper generation  |
| **SpeechRecognition + sounddevice** | Voice input           |
| **pyttsx3**                         | Text-to-speech        |
| **win10toast**                      | Desktop notifications |

🧪 Test Text Commands
| Action                    | Example Command             |
| ------------------------- | --------------------------- |
| Add a task                | `Wakeup at 3:45 am` |
| Show all tasks            | `show tasks`                |
| Complete a task by number | `complete task 0`           |
| Complete a task by name   | `mark wakeup complete`    |
| Delete one                | `delete task 0`             |
| Delete all                | `delete all tasks`          |
| Suggest random task       | `suggest task`              |
| Show help                 | `help` or `?`               |
| Exit chatbot              | `exit`                      |

👨‍💻 Developers (Python / VS Code)

If you want to customize or extend SmartDeskAI, use the source/ folder.

🧱 Step 1 — Clone and open
git clone https://github.com/<your-username>/SmartDeskAI.git
cd SmartDeskAI/source

🪄 Step 2 — Create and activate a virtual environment

CMD:

python -m venv .venv
.venv\Scripts\activate


PowerShell:

python -m venv .venv
.\.venv\Scripts\Activate.ps1

⚙️ Step 3 — Install dependencies
pip install -r ../requirements.txt

▶️ Step 4 — Run the app
python main.py


✅ You’ll see the tray app appear and wallpaper update immediately.

💼 Step 5 — Build Your Own Executable

After making changes, rebuild the EXE:

python -m PyInstaller --noconfirm --onefile --windowed ^
  --add-data "assets;assets" ^
  --add-data "output;output" ^
  main.py


Find the new executable in:

source\dist\SmartDeskAI.exe

🧠 Features

🎙️ Voice recognition (no PyAudio needed)

🗓️ Dynamic wallpaper showing real-time schedule

🔔 Smart reminders via Windows notifications

💬 Tray chatbot with natural language commands

🪄 Auto-launch on Windows startup

🧩 Offline operation after setup

🧰 Tech Stack
Component	Purpose
Python 3.14	Core language
Tkinter + PyStray	GUI & system tray
Pillow (PIL)	Wallpaper generation
SpeechRecognition + sounddevice	Voice input
pyttsx3	Text-to-speech
win10toast	Desktop notifications
📜 License

Released under the MIT License — feel free to use, modify, and share with proper credit.
See the full license text in the LICENSE file.

💬 Contributing

Contributions are welcome!
If you’d like to improve SmartDeskAI, you can:

Add calendar integrations (Google, Outlook)

Enhance the AI task parser

Improve voice accuracy

Design new wallpaper themes

Fork the repo and open a Pull Request! 🛠️

❤️ Credits

Built with ☕ and 💻 by [Thokhir Shaik]
Because your desktop deserves a personal assistant that thinks.
