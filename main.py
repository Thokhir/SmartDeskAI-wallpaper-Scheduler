# -*- coding: utf-8 -*-
"""
main.py — Final SmartDesk-AI Wallpaper Scheduler
All f-strings removed for full compatibility.
"""

import os
import ctypes
import winreg
from wallpaper_generator import generate_wallpaper
from tray_app import run_tray_with_chatbot


def enable_autostart(app_name="SmartDeskAI", script_path=None):
    """Register this script in Windows startup."""
    if script_path is None:
        script_path = os.path.abspath(__file__)

    key = winreg.HKEY_CURRENT_USER
    subkey = r"Software\Microsoft\Windows\CurrentVersion\Run"
    try:
        reg = winreg.OpenKey(key, subkey, 0, winreg.KEY_SET_VALUE)
    except FileNotFoundError:
        reg = winreg.CreateKey(key, subkey)

    command = 'pythonw "' + script_path + '"'
    winreg.SetValueEx(reg, app_name, 0, winreg.REG_SZ, command)
    winreg.CloseKey(reg)
    print("[AutoStart] Registered " + app_name + " to run at login.")


def set_windows_wallpaper(path):
    """Apply wallpaper to Windows desktop."""
    SPI_SETDESKWALLPAPER = 20
    ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, path, 3)
    print("Wallpaper set to: " + path)


def main():
    print("SmartDesk-AI Wallpaper starting...")
    enable_autostart()

    base_dir = os.path.dirname(__file__)
    schedule_file = os.path.join(base_dir, "schedule.json")
    output_path = os.path.join(base_dir, "output", "wallpaper.jpg")
    assets_dir = os.path.join(base_dir, "assets")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Generate initial wallpaper and set it
    generate_wallpaper(schedule_file, output_path, assets_dir)
    set_windows_wallpaper(output_path)

    # Launch tray and chatbot
    run_tray_with_chatbot()


if __name__ == "__main__":
    main()


