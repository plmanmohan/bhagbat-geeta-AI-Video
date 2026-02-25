import os
import random
import textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from config import VIDEO_WIDTH, VIDEO_HEIGHT


def create_background(sloka, meaning,chapter, verse, output_path):

    # ---- 1️⃣ Pick Random Background ----
    bg_folder = "assets/backgrounds"
    bg_files = os.listdir(bg_folder)
    selected_bg = random.choice(bg_files)
    bg_path = os.path.join(bg_folder, selected_bg)

    img = Image.open(bg_path).resize((VIDEO_WIDTH, VIDEO_HEIGHT))

    # ---- 2️⃣ Blur Background ----
    img = img.filter(ImageFilter.GaussianBlur(2))

    # ---- 3️⃣ Add Dark Overlay ----
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 130))
    img = Image.alpha_composite(img.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(img)

    # ---- 4️⃣ Load Fonts ----
    title_font = ImageFont.truetype(
        "assets/fonts/NotoSansDevanagari-Regular.ttf", 50
    )
    sloka_font = ImageFont.truetype(
        "assets/fonts/NotoSansDevanagari-Regular.ttf", 55
    )
    meaning_font = ImageFont.truetype(
        "assets/fonts/NotoSansDevanagari-Regular.ttf", 40
    )
    # ===============================
    # 🔷 TITLE (Top Center)
    # ===============================
    title_text = f"Chapter {chapter} | Shloka {verse}"

    title_bbox = draw.textbbox((0, 0), title_text, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]

    draw.text(
        ((VIDEO_WIDTH - title_width) / 2, 70),
        title_text,
        font=title_font,
        fill="white"
    )

    # ===============================
    # 🔷 SLOKA (Center)
    # ===============================
    wrapped_sloka = textwrap.fill(sloka, width=30)

    sloka_bbox = draw.multiline_textbbox(
        (0, 0),
        wrapped_sloka,
        font=sloka_font,
        spacing=15
    )

    sloka_width = sloka_bbox[2] - sloka_bbox[0]
    sloka_height = sloka_bbox[3] - sloka_bbox[1]

    sloka_x = (VIDEO_WIDTH - sloka_width) / 2
    sloka_y = (VIDEO_HEIGHT - sloka_height) / 2 - 50

    # Slight shadow for readability
    draw.multiline_text(
        (sloka_x + 2, sloka_y + 2),
        wrapped_sloka,
        font=sloka_font,
        fill="black",
        align="center",
        spacing=15
    )

    draw.multiline_text(
        (sloka_x, sloka_y),
        wrapped_sloka,
        font=sloka_font,
        fill="white",
        align="center",
        spacing=15
    )

    # ===============================
    # 🔷 MEANING (Lower Third)
    # ===============================
    wrapped_meaning = textwrap.fill(meaning, width=45)

    meaning_bbox = draw.multiline_textbbox(
        (0, 0),
        wrapped_meaning,
        font=meaning_font,
        spacing=10
    )

    meaning_width = meaning_bbox[2] - meaning_bbox[0]
    meaning_height = meaning_bbox[3] - meaning_bbox[1]

    meaning_x = (VIDEO_WIDTH - meaning_width) / 2
    meaning_y = VIDEO_HEIGHT - meaning_height - 80

    # Optional background strip behind meaning
    strip_height = meaning_height + 30
    strip = Image.new("RGBA", (VIDEO_WIDTH, strip_height), (0, 0, 0, 150))
    img.paste(strip, (0, int(meaning_y - 15)), strip)

    # Draw meaning text
    draw.multiline_text(
        (meaning_x, meaning_y),
        wrapped_meaning,
        font=meaning_font,
        fill="#FFD700",  # golden tone
        align="center",
        spacing=10
    )

    # ---- 7️⃣ Save Image ----
    img.convert("RGB").save(output_path)