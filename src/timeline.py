import random
from datetime import datetime


def create_timeline(images_data):
    if not images_data: return "No data"

    dated_images = [img for img in images_data if img.get("datetime")]
    dated_images.sort(key=lambda x: x["datetime"])

    if not dated_images: return "No dated images"

    html = '''
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <style>
        :root { 
            --primary: #6366f1;
            --line-color: #cbd5e1; 
            --text-main: #1e293b;
            --text-sub: #64748b;
        }

        body { 
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; 
            direction: rtl; 
            background: #f8fafc; 
            padding: 40px 20px; 
        }

        /* ריווח מימין כדי לפנות מקום לקו ציר הזמן */
        .timeline { position: relative; max-width: 750px; margin: auto; padding-right: 30px; }

        /* קו ציר זמן - מיושר לימין במקום באמצע */
        .timeline::before {
            content: ''; position: absolute; right: 0; top: 0;
            width: 4px; height: 100%; 
            background: linear-gradient(to bottom, transparent, var(--line-color) 50px, var(--line-color) calc(100% - 50px), transparent);
        }

        .entry { position: relative; width: 100%; margin: 30px 0; display: flex; align-items: center; justify-content: flex-start; }

        .card {
            width: 100%; padding: 20px; border-radius: 16px; background: white;
            border: 1px solid rgba(226, 232, 240, 0.7); 
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1); z-index: 2;
            position: relative; overflow: hidden;
            margin-right: 25px; /* מרחק מכרטיסייה לקו הציר */
        }

        /* פס צבע צידי עדין */
        .card::after {
            content: ''; position: absolute; top: 0; right: 0; width: 5px; height: 100%;
            background-color: var(--accent-color, var(--primary));
        }

        .card:hover { 
            transform: translateX(-5px); /* תזוזה קלה שמאלה באפקט מעבר עכבר */
            box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1);
            border-color: var(--primary);
        }

        .time-label {
            font-size: 0.8rem; font-weight: 700; color: var(--primary);
            margin-bottom: 8px; display: block; letter-spacing: 0.5px;
        }

        .filename { font-weight: 600; color: var(--text-main); font-size: 0.95rem; }

        .extra-details { 
            max-height: 0; overflow: hidden; transition: all 0.3s ease;
            font-size: 0.85em; color: var(--text-sub); 
        }
        .card:hover .extra-details { max-height: 100px; margin-top: 15px; padding-top: 10px; border-top: 1px solid #f1f5f9; }

        .gap-marker {
            width: 100%; text-align: right; margin: 40px 0; position: relative; z-index: 3;
        }
        .gap-marker span { 
            background: #e2e8f0; color: #334155; padding: 6px 16px; 
            border-radius: 30px; border: 1px solid var(--line-color); font-size: 0.8rem;
            display: inline-flex; align-items: center; gap: 8px; font-weight: 600;
            margin-right: -10px; /* יישור טיפה ימינה כדי לשבת יפה על הציר */
        }

        /* הנקודות על הציר */
        .dot { 
            position: absolute; right: -6px; /* ממרכז את הנקודה בדיוק על קו הציר */
            width: 16px; height: 16px; background: white; border: 3px solid var(--primary); 
            border-radius: 50%; z-index: 3; box-shadow: 0 0 0 4px #f8fafc;
        }

        .brand-icon { font-size: 1.3em; margin-left: 10px; color: var(--text-sub); transition: color 0.2s; }
        .card:hover .brand-icon { color: var(--primary); }
    </style>
    <div class="timeline">
    '''

    colors = ["#6366f1", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6", "#ec4899"]

    # אייקונים חדשים ומעודכנים (נוספו גם עוד מותגים נפוצים)
    brand_icons = {
        "apple": "fa-brands fa-apple",
        "samsung": "fa-brands fa-android",
        "canon": "fa-solid fa-camera-retro",
        "nikon": "fa-solid fa-camera",
        "sony": "fa-solid fa-compact-disc",
        "xiaomi": "fa-solid fa-mobile-button"
    }

    current_color = random.choice(colors)
    last_day = str(dated_images[0]["datetime"][0:10])

    for i, img in enumerate(dated_images):
        if i > 0:
            fmt = '%Y:%m:%d %H:%M:%S'
            t1 = datetime.strptime(str(dated_images[i - 1]["datetime"]), fmt)
            t2 = datetime.strptime(str(img["datetime"]), fmt)

            if t1.date() != t2.date():
                new_date_str = t2.strftime('%d/%m/%Y')
                # שינוי אייקון התאריך
                html += f'<div class="gap-marker"><span><i class="fa-solid fa-calendar-check"></i> תאריך חדש: {new_date_str}</span></div>'

        day = str(img["datetime"][0:10])
        if day != last_day:
            current_color = random.choice([c for c in colors if c != current_color])
            last_day = day

        make = img.get("camera_make", "").lower()
        # שינוי אייקון ברירת המחדל
        icon_class = "fa-regular fa-file-image"

        for brand, icon in brand_icons.items():
            if brand in make:
                icon_class = icon
                break

        html += f'''
                <div class="entry">
                    <div class="dot" style="border-color: {current_color};"></div>
                    <div class="card" style="--accent-color: {current_color};">
                        <span class="time-label">{img["datetime"]}</span>
                        <div style="display: flex; align-items: center;">
                            <i class="{icon_class} brand-icon"></i>
                            <span class="filename">{img["filename"]}</span>
                        </div>

                        <div class="extra-details">
                            <div><i class="fa-solid fa-gear" style="width: 20px;"></i> מודל: {img.get("camera_model", "Unknown")}</div>
                        </div>
                    </div>
                </div>
                '''

    html += '</div>'
    return html
