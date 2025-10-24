def generate_wallpaper(schedule_file, output_file, assets_dir, resolution=(1920, 1080)):
    import datetime
    import json
    import os
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance


    hour = datetime.datetime.now().hour
    if 6 <= hour < 12:
        category = "morning"
    elif 12 <= hour < 18:
        category = "afternoon"
    elif 18 <= hour < 21:
        category = "evening"
    else:
        category = "night"

    # --- Choose background image (case-insensitive, supports jpg/jpeg/png) ---
    bg = None
    for ext in ("jpg", "jpeg", "png", "JPG", "JPEG", "PNG"):
        path = os.path.join(assets_dir, f"{category}.{ext}")
        if os.path.exists(path):
            bg = Image.open(path).convert("RGB").resize(resolution)
            print(f"[Wallpaper] Using background: {path}")
            break
    if bg is None:
        print(f"[Wallpaper] No background found for {category}, using solid color fallback.")
        colors = {
            "morning": (255, 250, 240),
            "afternoon": (204, 229, 255),
            "evening": (255, 204, 153),
            "night": (25, 25, 45)
        }
        bg = Image.new("RGB", resolution, colors[category])

    # Slight dim effect for better text contrast
    bg = ImageEnhance.Brightness(bg).enhance(0.8)
    draw = ImageDraw.Draw(bg)

    # --- Load fonts with different sizes ---
    try:
        # Header font (large, bold if available)
        bold_font_path = os.path.join(assets_dir, "arialbd.ttf")
        regular_font_path = os.path.join(assets_dir, "arial.ttf")

        if os.path.exists(bold_font_path):
            header_font = ImageFont.truetype(bold_font_path, 72)
        elif os.path.exists(regular_font_path):
            header_font = ImageFont.truetype(regular_font_path, 72)
        else:
            header_font = ImageFont.truetype("arial.ttf", 50)

        # Date font (medium)
        if os.path.exists(regular_font_path):
            date_font = ImageFont.truetype(regular_font_path, 46)
        else:
            date_font = ImageFont.truetype("arial.ttf", 36)

        # Task font (smaller but readable)
        if os.path.exists(regular_font_path):
            task_font = ImageFont.truetype(regular_font_path, 38)
        else:
            task_font = ImageFont.truetype("arial.ttf", 26)

    except Exception as e:
        print("[Wallpaper] Font loading failed, using default font:", e)
        header_font = date_font = task_font = ImageFont.load_default()

    # --- Header and Date (right side) ---
    x_offset = resolution[0] * 0.55
    now = datetime.datetime.now().strftime("%A, %d %B %Y  %I:%M %p")

    draw.text((x_offset, 60), f"{category.capitalize()} Schedule",
              fill=(255, 255, 255), font=header_font)
    draw.text((x_offset, 150), now, fill=(220, 220, 220), font=date_font)

    # --- Load and Draw Schedule ---
    try:
        with open(schedule_file, "r") as f:
            schedule = json.load(f)
    except Exception:
        schedule = []

    y = 200  # start below the headers
    for i, t in enumerate(schedule):
        status = t.get("Status", "Pending")
        color = (0, 255, 0) if status.lower() == "completed" else (255, 255, 255)
        line = f"{i+1}. {t.get('Time','')} - {t.get('Task','')} ({status})"
        draw.text((x_offset, y), line, fill=color, font=task_font)
        y += 50  # line spacing
        if y > resolution[1] - 100:
            break

    # --- Save output ---
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    bg.save(output_file)
    print(f"[Wallpaper] Generated for {category}: {output_file}")
    return output_file


