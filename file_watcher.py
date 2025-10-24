import time
import os
from wallpaper_generator import generate_wallpaper

def watch_schedule(schedule_path, output_path, assets_dir, interval=10):
    print("Watching for schedule changes...")
    last_mtime = 0
    while True:
        try:
            mtime = os.path.getmtime(schedule_path)
            if mtime != last_mtime:
                last_mtime = mtime
                generate_wallpaper(schedule_path, output_path, assets_dir)
        except FileNotFoundError:
            pass
        time.sleep(interval)
