# 🎥 BanglaGuard Dataset Preprocessor

A fully automated Python tool to preprocess **3-second audio-visual clips** into a structured, model-ready dataset for research on unsafe content detection in Bangla children's videos.

This script is built as part of the research project:

> 🧠 **BanglaGuard: A Multimodal Deep Learning Approach for Audio-Visual Detection and Classification of Unsafe Content in Bangla YouTube Kids Videos**

It handles every step — from raw clips to organized data — including:
- 🎞️ Video resizing, trimming, and formatting
- 🔊 Audio extraction and synchronization
- 🗂️ Automatic label-based folder organization
- 🪪 Metadata CSV creation for model training
- ✅ Dataset validation, duration checks, and class distribution summary

---

## 📚 Table of Contents

1. [Overview](#overview)  
2. [Requirements](#requirements)  
3. [Folder Structure](#folder-structure)  
4. [Raw Clip Naming Convention](#raw-clip-naming-convention)  
5. [Installation](#installation)  
6. [How to Run](#how-to-run)  
7. [Output Structure](#output-structure)  
8. [Metadata CSV](#metadata-csv)  
9. [Re-running & Incremental Processing](#re-running--incremental-processing)  
10. [Validation & Quality Checks](#validation--quality-checks)  
11. [Tips for a Professional Repo](#tips-for-a-professional-repo)  
12. [License](#license)  
13. [Author](#author)  

---

## 🧠 Overview

This project automates the dataset preparation pipeline for multimodal content classification tasks. It takes manually cut **3-second video clips** and processes them into a format suitable for deep learning models.

The tool:
- Standardizes video: `224×224`, `22 fps`, 3.0 s  
- Extracts audio: `.wav`, mono, `16 kHz`, 3.0 s  
- Organizes files by class  
- Generates `metadata.csv`  
- Validates clip duration and reports dataset balance

---

## ✅ Requirements

| Tool | Purpose | Installation |
|------|--------|--------------|
| 🐍 **Python 3.8+** | Runs the script | [Download](https://www.python.org/downloads/) |
| 📦 **pandas** | CSV handling | `pip install pandas` |
| 🎥 **FFmpeg** | Video/audio processing | [Download](https://ffmpeg.org/download.html) *(Add `ffmpeg/bin` to PATH)* |

---

## 📁 Folder Structure

Before running the script, your project folder should look like this:

```

BanglaGuard-Dataset-Preprocessor/
│
├── process_dataset.py        # main automation script
├── requirements.txt          # dependency list
├── sample_raw/               # demo clips (optional for testing)
│
└── raw/                      # place your manually cut 3s clips here

```

---

## ✂️ Raw Clip Naming Convention

Each raw clip must follow this naming pattern:

```

<originalVideoID>*<label>*<clipNumber>.mp4

````

✅ **Examples:**
- `nAJIQgfpT2g_safe_001.mp4`
- `Abc123_unsafe_audio_002.mp4`
- `Pqrs456_unsafe_video_010.mp4`
- `Xyz789_unsafe_both_003.mp4`

📌 **Label must be one of:**
- `safe`
- `unsafe_audio`
- `unsafe_video`
- `unsafe_both`

This naming convention ensures the script can detect labels and organize processed data correctly.

---

## ⚙️ Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/BanglaGuard-Dataset-Preprocessor.git
cd BanglaGuard-Dataset-Preprocessor
````

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

3. **(Optional) Test with sample data:**

```bash
cp -r sample_raw/* raw/
```

---

## ▶️ How to Run

Simply execute:

```bash
python process_dataset.py
```

The script will:

1. Scan the `raw/` folder for `.mp4` clips.
2. Detect their labels from filenames.
3. Process each clip:

   * Resize to `224×224`
   * Fix frame rate to `22 fps`
   * Trim or pad duration to `3.00 s`
   * Extract audio (`.wav`, `16 kHz`, mono)
4. Organize processed files by label.
5. Generate a metadata file for training.

---

## 📂 Output Structure

After processing, your folder will look like this:

```
BanglaGuard-Dataset-Preprocessor/
│
├── raw/                          # original 3s clips (unchanged)
│
├── processed/
│   ├── video/
│   │   ├── safe/
│   │   ├── unsafe_audio/
│   │   ├── unsafe_video/
│   │   └── unsafe_both/
│   │
│   ├── audio/
│   │   ├── safe/
│   │   ├── unsafe_audio/
│   │   ├── unsafe_video/
│   │   └── unsafe_both/
│   │
│   └── metadata.csv
│
└── process_dataset.py
```

---

## 🪪 Metadata CSV

The script automatically creates `processed/metadata.csv` with a row for each clip:

| filename                | video_id    | label        | video_path                                               | audio_path                                               |
| ----------------------- | ----------- | ------------ | -------------------------------------------------------- | -------------------------------------------------------- |
| nAJIQgfpT2g_safe_001    | nAJIQgfpT2g | safe         | processed/video/safe/nAJIQgfpT2g_safe_001.mp4            | processed/audio/safe/nAJIQgfpT2g_safe_001.wav            |
| Abc123_unsafe_audio_001 | Abc123      | unsafe_audio | processed/video/unsafe_audio/Abc123_unsafe_audio_001.mp4 | processed/audio/unsafe_audio/Abc123_unsafe_audio_001.wav |
| Xyz789_unsafe_video_001 | Xyz789      | unsafe_video | processed/video/unsafe_video/Xyz789_unsafe_video_001.mp4 | processed/audio/unsafe_video/Xyz789_unsafe_video_001.wav |

---

## 🔁 Re-running & Incremental Processing

You can safely run the script multiple times.

* ✅ Already-processed clips are automatically **skipped**.
* ✅ New clips in `raw/` will be processed and appended to `metadata.csv`.
* ✅ Existing processed files and metadata remain unchanged.

---

## 🔍 Validation & Quality Checks

The script performs several automatic checks:

* ⏱ Ensures clip duration ≈ **3.00 s** (±0.05 s)
* ⚠️ Warns if any video/audio is too short or too long
* 🧪 Prints dataset label distribution:

```
📊 Dataset Label Distribution:
  safe: 420 clips (62.34%)
  unsafe_audio: 150 clips (21.64%)
  unsafe_video: 80 clips (11.54%)
  unsafe_both: 24 clips (4.48%)
  Total: 674 clips
```


---

## 📝 License

This project is released under the **MIT License**.
You’re free to use, modify, and distribute it for research and educational purposes.

---

## 👨‍🔬 Author

This tool was created as part of a thesis research project on **unsafe content detection in Bangla YouTube kids videos**.
It is designed to be modular and reusable for any multimodal dataset preprocessing workflow.

---

## 📣 Citation (Optional)

If you use this tool in your research, please consider citing:

> “BanglaGuard: A Multimodal Deep Learning Approach for Audio-Visual Detection and Classification of Unsafe Content in Bangla YouTube Kids Videos.”

---

```

