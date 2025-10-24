"""
SmartDeskAI — Tray App + Enhanced Voice Commands (Python 3.14 compatible)
"""
import os
import sys

def resource_path(relative_path):
    """
    Get absolute path to resource (works for both development and PyInstaller EXE)
    - In normal Python runs: uses current directory
    - In bundled EXE (PyInstaller): uses sys._MEIPASS temporary folder
    """
    try:
        # If running as bundled EXE
        base_path = sys._MEIPASS
    except AttributeError:
        # If running as a normal Python script
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


import tkinter as tk
from tkinter import ttk
import pystray
from PIL import Image
import os, threading, ctypes, time, warnings, io
import numpy as np, sounddevice as sd, soundfile as sf
from win10toast import ToastNotifier
import pyttsx3, speech_recognition as sr

# ---------- Auto-configuring Microphone (sounddevice) ----------
class MicrophoneFallback:
    """sounddevice microphone recorder for Python 3.14 (no PyAudio)."""
    def __init__(self, duration=7):
        self.duration = duration
        self.device_index = 9      # ✅ your working mic index (from sd.query_devices())
        self.stream = None

    def __enter__(self):
        self.stream = io.BytesIO()
        try:
            device_info = sd.query_devices(self.device_index, 'input')
            sample_rate = int(device_info['default_samplerate'])
            channels = max(1, int(device_info['max_input_channels']))
            print(f"[Voice] Using device {self.device_index} ({sample_rate} Hz, {channels} ch)")

            data = sd.rec(
                int(self.duration * sample_rate),
                samplerate=sample_rate,
                channels=channels,
                dtype='int16',
                device=self.device_index
            )
            sd.wait()
            sf.write(self.stream, data, sample_rate, format='WAV')
            self.stream.seek(0)
            return self  # return itself so .stream can be used
        except Exception as e:
            print(f"[Voice] Error accessing microphone: {e}")
            raise

    def __exit__(self, *args):
        pass


# ---------- Imports ----------
warnings.filterwarnings("ignore", category=UserWarning, module="pkg_resources")
from schedule import load_schedule, save_schedule, complete_task, delete_task, delete_all_tasks
from scheduler_ai import generate_task_suggestion, parse_natural_task
from wallpaper_generator import generate_wallpaper

BASE_DIR = os.path.dirname(__file__)
SCHEDULE_FILE = os.path.join(BASE_DIR, "schedule.json")
OUTPUT_PATH = os.path.join(BASE_DIR, "output", "wallpaper.jpg")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")


# ---------- Wallpaper Setter ----------
def set_windows_wallpaper(path):
    SPI_SETDESKWALLPAPER = 20
    ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, path, 3)
    print(f"[Wallpaper] Set to: {path}")


# ---------- Reminder Thread ----------
def reminder_watcher():
    toaster = ToastNotifier()
    last_notified = set()
    print("[Reminder] Watching schedule...")
    while True:
        try:
            schedule = load_schedule(SCHEDULE_FILE)
            now = time.strftime("%I:%M %p").lstrip("0")
            for i, task in enumerate(schedule):
                if (task.get("Status", "").lower() == "pending"
                        and task.get("Time", "").lower() == now.lower()
                        and i not in last_notified):
                    msg = f"It's {task['Time']} — {task['Task']}"
                    toaster.show_toast("SmartDeskAI Reminder", msg, duration=10, threaded=True)
                    print("[Reminder]", msg)
                    last_notified.add(i)
        except Exception as e:
            print("[Reminder] Error:", e)
        time.sleep(60)


# ---------- Voice Engine ----------
engine = pyttsx3.init()
engine.setProperty("rate", 175)
def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception:
        pass


# ---------- Chatbot ----------
class ChatbotWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("SmartDeskAI Chatbot")
        self.root.attributes("-alpha", 0.92)
        self.root.geometry("480x320+60+600")
        self.root.configure(bg="black")

        self.entry = ttk.Entry(root)
        self.entry.pack(pady=10, padx=10, fill="x")
        self.entry.bind("<Return>", self.process_command)

        self.mic_button = ttk.Button(root, text="🎤 Speak", command=self.voice_command)
        self.mic_button.pack(pady=5)

        self.output = tk.Text(root, height=12, fg="white", bg="black", wrap="word")
        self.output.pack(pady=5, padx=10, fill="both")
        self.output.config(state="disabled")

        self.append_output("💡 Type or click 🎤 then speak (say 'help' for commands).")
        speak("Smart Desk AI ready. Say help to hear commands.")

    def append_output(self, text):
        self.output.config(state="normal")
        self.output.insert(tk.END, text + "\n")
        self.output.see(tk.END)
        self.output.config(state="disabled")

    def refresh_wallpaper(self):
        generate_wallpaper(SCHEDULE_FILE, OUTPUT_PATH, ASSETS_DIR)
        set_windows_wallpaper(OUTPUT_PATH)

    def show_help(self):
        help_text = (
            "📘 SmartDeskAI Help Menu:\n"
            "• Add a new task: tahajjud namaz at 3:45 am\n"
            "• Show all tasks: show tasks\n"
            "• Complete a task: complete task 1 OR mark tahajjud complete\n"
            "• Delete a task: delete task 0 OR delete all tasks\n"
            "• Suggest random task: suggest task\n"
            "• Exit chatbot: exit\n"
            "🪄 Tip: Say 'add task drink water at 7 am'."
        )
        self.append_output(help_text)
        speak("Here are the available commands.")

    # ---------- Command Processing ----------
    def process_command(self, event=None, spoken_text=None):
        user_input = (spoken_text or self.entry.get()).strip().lower()
        self.entry.delete(0, tk.END)
        if not user_input:
            return

        print("[Command]", user_input)
        if user_input == "exit":
            self.append_output("Closing chatbot...")
            speak("Goodbye.")
            self.root.destroy()
            return
        elif user_input in ("help", "?"):
            self.show_help()
        elif user_input == "show tasks":
            schedule = load_schedule(SCHEDULE_FILE)
            if not schedule:
                self.append_output("No tasks available.")
                speak("You have no tasks.")
            else:
                self.append_output("📋 Your Tasks:")
                for i, t in enumerate(schedule):
                    self.append_output(f"{i}: {t['Time']} - {t['Task']} ({t['Status']})")
                speak(f"You have {len(schedule)} tasks.")
        elif user_input == "suggest task":
            schedule = load_schedule(SCHEDULE_FILE)
            suggestion = generate_task_suggestion(schedule)
            self.append_output(f"Suggested: {suggestion['Time']} - {suggestion['Task']}")
            schedule.append(suggestion)
            save_schedule(SCHEDULE_FILE, schedule)
            speak(f"Try this: {suggestion['Task']}")
        elif user_input == "delete all tasks":
            delete_all_tasks(SCHEDULE_FILE)
            self.append_output("All tasks cleared.")
            speak("All tasks deleted.")
        elif user_input.startswith("delete task"):
            try:
                idx = int(user_input.split()[-1])
                delete_task(SCHEDULE_FILE, idx)
                self.append_output(f"Task {idx} deleted.")
                speak("Task deleted.")
            except Exception:
                self.append_output("Invalid index for deletion.")
                speak("Invalid number.")
        elif user_input.startswith("complete task"):
            try:
                idx = int(user_input.split()[-1])
                complete_task(SCHEDULE_FILE, idx)
                self.append_output(f"Task {idx} marked complete.")
                speak("Task marked complete.")
            except Exception:
                self.append_output("Invalid index for completion.")
                speak("Invalid number.")
        else:
            text = user_input.replace("add task", "").replace(":", "").strip()
            if text.startswith("mark") and "complete" in text:
                name = text.replace("mark", "").replace("complete", "").strip()
                schedule = load_schedule(SCHEDULE_FILE)
                for i, t in enumerate(schedule):
                    if name.lower() in t["Task"].lower():
                        complete_task(SCHEDULE_FILE, i)
                        self.append_output(f"Marked '{t['Task']}' complete.")
                        speak(f"{t['Task']} marked complete.")
                        break
                else:
                    self.append_output("No matching task found.")
                    speak("No matching task found.")
            else:
                task, time_part = parse_natural_task(text)
                if task and time_part:
                    schedule = load_schedule(SCHEDULE_FILE)
                    schedule.append({"Time": time_part, "Task": task, "Status": "Pending"})
                    save_schedule(SCHEDULE_FILE, schedule)
                    self.append_output(f"Added: {time_part} - {task}")
                    speak(f"Task added: {task} at {time_part}.")
                else:
                    self.append_output("Invalid command or format. Type 'help' for examples.")
                    speak("I didn't understand that.")

        self.refresh_wallpaper()

    # ---------- Voice ----------
    def voice_command(self):
        recognizer = sr.Recognizer()
        try:
            self.append_output("🎙️ Listening... Please speak clearly.")
            speak("Listening...")

            mic_fallback = MicrophoneFallback(duration=7)
            with mic_fallback as audio_source:
                with sr.AudioFile(audio_source.stream) as source:
                    recognizer.adjust_for_ambient_noise(source, duration=1)
                    self.append_output("🧠 Processing your voice...")
                    audio = recognizer.record(source)

            text = recognizer.recognize_google(audio)
            self.append_output(f"🗣️ You said: {text}")
            self.process_command(spoken_text=text)

        except sr.UnknownValueError:
            self.append_output("😕 Sorry, I didn't catch that. Try again.")
            speak("Sorry, I didn't catch that.")
        except sr.RequestError:
            self.append_output("🌐 Voice recognition service unavailable.")
            speak("Voice recognition service unavailable.")
        except Exception as e:
            self.append_output(f"⚠️ Microphone error: {e}")
            speak("Microphone error.")


# ---------- Tray ----------
def run_tray_with_chatbot():
    threading.Thread(target=reminder_watcher, daemon=True).start()

    def on_show_chatbot(icon, item):
        threading.Thread(target=open_chatbot_window, daemon=True).start()
    def on_reload_wallpaper(icon, item):
        generate_wallpaper(SCHEDULE_FILE, OUTPUT_PATH, ASSETS_DIR)
        set_windows_wallpaper(OUTPUT_PATH)
    def on_exit(icon, item):
        icon.stop()
    def open_chatbot_window():
        root = tk.Tk()
        ChatbotWindow(root)
        root.mainloop()

    icon_image = Image.new("RGB", (64, 64), color="black")
    menu = pystray.Menu(
        pystray.MenuItem("Show Chatbot", on_show_chatbot),
        pystray.MenuItem("Reload Wallpaper", on_reload_wallpaper),
        pystray.MenuItem("Exit", on_exit)
    )
    pystray.Icon("SmartDeskAI", icon_image, "SmartDesk-AI Scheduler", menu).run()
