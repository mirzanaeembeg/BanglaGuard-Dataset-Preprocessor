import os
import subprocess
import pandas as pd
from collections import Counter

# ====== CONFIG ======
RAW_DIR = "raw"
OUT_ROOT = "processed"
OUT_VIDEO_DIR = os.path.join(OUT_ROOT, "video")
OUT_AUDIO_DIR = os.path.join(OUT_ROOT, "audio")
OUT_CSV = os.path.join(OUT_ROOT, "metadata.csv")
CLIP_DURATION = 3.0
RESOLUTION = "224:224"
FPS = 22
AUDIO_RATE = 16000
LABELS = ["safe", "unsafe_audio", "unsafe_video", "unsafe_both"]
DURATION_TOLERANCE = 0.05
# ====================

# Create main label folders
for label in LABELS:
    os.makedirs(os.path.join(OUT_VIDEO_DIR, label), exist_ok=True)
    os.makedirs(os.path.join(OUT_AUDIO_DIR, label), exist_ok=True)

# Load existing metadata
if os.path.exists(OUT_CSV):
    existing_df = pd.read_csv(OUT_CSV)
    existing_names = set(existing_df["filename"].tolist())
else:
    existing_df = pd.DataFrame()
    existing_names = set()

new_entries = []

def run_ffmpeg(cmd):
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def get_duration(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )
    try:
        return float(result.stdout.strip())
    except:
        return None

def detect_label(name: str):
    n = name.lower()
    if "unsafe_audio" in n:
        return "unsafe_audio"
    elif "unsafe_video" in n:
        return "unsafe_video"
    elif "unsafe_both" in n:
        return "unsafe_both"
    elif n.startswith("safe"):
        return "safe"
    else:
        return "unknown"

for file in os.listdir(RAW_DIR):
    if file.endswith(".mp4"):
        base = os.path.splitext(file)[0]

        if base in existing_names:
            print(f"Skipping already processed: {file}")
            continue

        in_path = os.path.join(RAW_DIR, file)
        label = detect_label(base)

        if label == "unknown":
            print(f"⚠️ Could not detect label for {file}, skipping.")
            continue

        out_video = os.path.join(OUT_VIDEO_DIR, label, base + ".mp4")
        out_audio = os.path.join(OUT_AUDIO_DIR, label, base + ".wav")

        print("Processing:", file)

        # === Process video
        run_ffmpeg([
            "ffmpeg", "-y", "-i", in_path,
            "-vf", f"scale={RESOLUTION},fps={FPS},pad=ceil(iw/2)*2:ceil(ih/2)*2",
            "-t", str(CLIP_DURATION),
            "-c:v", "libx264", "-preset", "fast", "-crf", "23",
            "-c:a", "aac", "-ar", str(AUDIO_RATE), "-ac", "1",
            out_video
        ])

        # === Process audio
        run_ffmpeg([
            "ffmpeg", "-y", "-i", in_path,
            "-ar", str(AUDIO_RATE), "-ac", "1",
            "-t", str(CLIP_DURATION),
            "-af", f"apad=pad_dur={CLIP_DURATION}",
            out_audio
        ])

        # === Validate durations
        v_dur = get_duration(out_video)
        a_dur = get_duration(out_audio)
        if v_dur and abs(v_dur - CLIP_DURATION) > DURATION_TOLERANCE:
            print(f"⚠️ VIDEO not 3s: {base} is {v_dur:.2f}s")
        if a_dur and abs(a_dur - CLIP_DURATION) > DURATION_TOLERANCE:
            print(f"⚠️ AUDIO not 3s: {base} is {a_dur:.2f}s")

        # === Extract video_id (before first underscore)
        video_id = base.split("_")[0]

        new_entries.append({
            "filename": base,
            "video_id": video_id,
            "label": label,
            "video_path": out_video.replace("\\", "/"),
            "audio_path": out_audio.replace("\\", "/")
        })

# Save metadata
if new_entries:
    new_df = pd.DataFrame(new_entries)
    final_df = pd.concat([existing_df, new_df], ignore_index=True)
    final_df.to_csv(OUT_CSV, index=False)
    print(f"\n✅ Metadata updated at {OUT_CSV}")
else:
    print("\n✅ No new files to process.")

# Show label balance
if os.path.exists(OUT_CSV):
    df = pd.read_csv(OUT_CSV)
    counts = Counter(df["label"].tolist())
    print("\n📊 Dataset Label Distribution:")
    total = sum(counts.values())
    for lbl, cnt in counts.items():
        pct = (cnt / total) * 100
        print(f"  {lbl}: {cnt} clips ({pct:.2f}%)")
    print(f"  Total: {total} clips")
