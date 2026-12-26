import glob
import os
import subprocess

# assets/ فولڈر میں 1.jpg سے 6.jpg تک یہ تصاویر رکھیں:
# 1.jpg -> نیلے پھولوں پر نیلا طوطا (3.0s) - اوپننگ شاٹ
# 2.jpg -> شاخ پر بیٹھے دو نیلے طوطے (2.5s) - قریبی جوڑی شاٹ
# 3.jpg -> درخت پر بہت سارے نیلے پرندے (2.5s) - ٹولی / بیک گراؤنڈ شاٹ
# 4.jpg -> پانی میں گرتا قطرہ اور لہریں (2.0s) - ڈیٹیل شاٹ
# 5.jpg -> شاخ پر دو سبز طوطے (2.5s) - واٹر مارک کراپ شدہ
# 6.jpg -> جنگل میں دھوپ کی کرنیں (2.5s) - آؤٹرو شاٹ

os.makedirs("output", exist_ok=True)
images = sorted(glob.glob("assets/*.jpg"))

if not images:
    raise SystemExit("assets/ میں 1.jpg سے 6.jpg تک تصاویر رکھیں۔")

list_path = "output/inputs.txt"
durations = [3.0, 2.5, 2.5, 2.0, 2.5, 2.5]

with open(list_path, "w", encoding="utf-8") as f:
    for idx, img in enumerate(images):
        dur = durations[idx] if idx < len(durations) else 2.5
        f.write(f"file '{os.path.abspath(img)}'\n")
        f.write(f"duration {dur}\n")
    f.write(f"file '{os.path.abspath(images[-1])}'\n")

vf = (
    "scale=1080:1920:force_original_aspect_ratio=decrease,"
    "pad=1080:1920:(ow-iw)/2:(oh-ih)/2,format=yuv420p"
)

cmd = [
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_path,
    "-vf", vf, "-r", "30", "-c:v", "libx264", "output/reel.mp4"
]

# اگر assets/audio.mp3 موجود ہو تو پس منظر کی آواز بھی جوڑ دیں
if os.path.exists("assets/audio.mp3"):
    cmd = [
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_path,
        "-i", "assets/audio.mp3", "-vf", vf, "-r", "30",
        "-c:v", "libx264", "-c:a", "aac", "-shortest", "output/reel.mp4"
    ]

subprocess.run(cmd, check=True)
