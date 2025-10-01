# 🎥 BanglaGuard Dataset Preprocessor

A fully automated Python tool to preprocess **3-second audio-visual clips** into a structured, model-ready dataset for research on unsafe content detection in Bangla children's videos.

This script is built as part of the research project:

> 🧠 **BanglaGuard: A Multimodal Deep Learning Approach for Audio-Visual Detection and Classification of Unsafe Content in Bangla YouTube Kids Videos**

---

## 📋 Table of Contents

1. [Overview](#-overview)
2. [Features](#-features)
3. [System Requirements](#-system-requirements)
4. [Installation Guide](#-installation-guide)
   - [Step 1: Install Python](#step-1-install-python)
   - [Step 2: Install FFmpeg](#step-2-install-ffmpeg)
   - [Step 3: Download This Repository](#step-3-download-this-repository)
   - [Step 4: Install Python Dependencies](#step-4-install-python-dependencies)
5. [Folder Structure Setup](#-folder-structure-setup)
6. [Raw Clip Naming Convention](#-raw-clip-naming-convention)
7. [How to Run](#-how-to-run)
8. [Understanding the Output](#-understanding-the-output)
9. [Metadata CSV Format](#-metadata-csv-format)
10. [Re-running & Incremental Processing](#-re-running--incremental-processing)
11. [Configuration Options](#-configuration-options)
12. [Troubleshooting](#-troubleshooting)
13. [Best Practices](#-best-practices)
14. [License](#-license)
15. [Citation](#-citation)
16. [Contact](#-contact)

---

## 🧠 Overview

This project automates the dataset preparation pipeline for multimodal content classification tasks. It takes manually cut **3-second video clips** and processes them into a format suitable for deep learning models.

**What the tool does:**
- Standardizes all videos to `224×224` resolution at `22 fps`
- Extracts synchronized audio as mono `.wav` files at `16 kHz`
- Organizes files into labeled folders automatically
- Generates a comprehensive `metadata.csv` for model training
- Validates clip duration and reports dataset statistics
- Supports incremental processing (skip already processed clips)

**Processing Specifications:**
- **Video Output:** H.264 codec, 224×224 px, 22 fps, 3.0 seconds
- **Audio Output:** WAV format, mono channel, 16 kHz, 3.0 seconds
- **Labels Supported:** `safe`, `unsafe_audio`, `unsafe_video`, `unsafe_both`

---

## ✨ Features

- ✅ **Fully Automated:** One command processes all clips
- ✅ **Incremental Processing:** Only processes new clips on re-run
- ✅ **Quality Validation:** Checks duration accuracy (±0.05s tolerance)
- ✅ **Dataset Statistics:** Displays class distribution automatically
- ✅ **Cross-Platform:** Works on Windows, macOS, and Linux
- ✅ **Error Handling:** Clear warnings for problematic clips
- ✅ **Reproducible:** Consistent output for research repeatability

---

## 💻 System Requirements

| Component | Minimum Requirement |
|-----------|---------------------|
| **Operating System** | Windows 10/11, macOS 10.14+, Ubuntu 18.04+ |
| **Python** | Version 3.8 or higher |
| **RAM** | 4 GB (8 GB recommended) |
| **Storage** | 2 GB free space + space for your dataset |
| **Internet** | Required for initial setup only |

---

## 🔧 Installation Guide

### Step 1: Install Python

**Check if Python is already installed:**

Open your terminal (Command Prompt on Windows, Terminal on macOS/Linux) and type:

```bash
python --version
```

or

```bash
python3 --version
```

If you see `Python 3.8` or higher, skip to Step 2.

**If Python is not installed:**

#### Windows:
1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Download the latest Python 3 installer (e.g., Python 3.11)
3. **Important:** During installation, check the box "Add Python to PATH"
4. Click "Install Now"
5. After installation, close and reopen your terminal
6. Verify by typing: `python --version`

#### macOS:
```bash
# Install using Homebrew (recommended)
# First install Homebrew if you don't have it:
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Then install Python:
brew install python3
```

#### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3 python3-pip -y
```

---

### Step 2: Install FFmpeg

FFmpeg is essential for video and audio processing. It must be installed and accessible from the command line.

#### 🪟 Windows Installation:

1. **Download FFmpeg:**
   - Visit [gyan.dev/ffmpeg/builds](https://www.gyan.dev/ffmpeg/builds/)
   - Download **ffmpeg-release-essentials.zip** (around 70-80 MB)

2. **Extract the Files:**
   - Right-click the downloaded ZIP file and select "Extract All"
   - Extract to `C:\ffmpeg` (create this folder if needed)
   - You should now have: `C:\ffmpeg\bin\ffmpeg.exe`

3. **Add FFmpeg to System PATH:**
   - Press `Windows Key + S` and search for "Environment Variables"
   - Click "Edit the system environment variables"
   - In the System Properties window, click "Environment Variables"
   - Under "System variables", find and select "Path", then click "Edit"
   - Click "New" and add: `C:\ffmpeg\bin`
   - Click "OK" on all windows to save
   - **Important:** Close and reopen any open terminals

4. **Verify Installation:**
   ```bash
   ffmpeg -version
   ```
   You should see version information displayed.

#### 🍎 macOS Installation:

```bash
# Using Homebrew (easiest method)
brew install ffmpeg

# Verify installation
ffmpeg -version
```

If you don't have Homebrew, install it first:
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

#### 🐧 Linux Installation (Ubuntu/Debian):

```bash
# Update package list
sudo apt update

# Install FFmpeg
sudo apt install ffmpeg -y

# Verify installation
ffmpeg -version
```

**For other Linux distributions:**
- **Fedora:** `sudo dnf install ffmpeg`
- **Arch:** `sudo pacman -S ffmpeg`
- **CentOS:** Requires EPEL repository first

---

### Step 3: Download This Repository

**Option A: Using Git (Recommended)**

If you have Git installed:
```bash
git clone https://github.com/mirzanaeembeg/BanglaGuard-Dataset-Preprocessor.git
cd BanglaGuard-Dataset-Preprocessor
```

**Option B: Download as ZIP**

1. Click the green "Code" button on this GitHub page
2. Select "Download ZIP"
3. Extract the ZIP file to your preferred location
4. Open terminal and navigate to the extracted folder:
   ```bash
   cd path/to/BanglaGuard-Dataset-Preprocessor
   ```

---

### Step 4: Install Python Dependencies

The script requires the `pandas` library for CSV handling.

**Install using pip:**

```bash
pip install pandas
```

Or if you're using Python 3 specifically:

```bash
pip3 install pandas
```

**Verify installation:**
```bash
python -c "import pandas; print(pandas.__version__)"
```

You should see a version number (e.g., `2.0.3`).

---

## 📁 Folder Structure Setup

After installation, create the required folder structure:

```
BanglaGuard-Dataset-Preprocessor/
│
├── process_dataset.py        # The main script (already included)
│
└── raw/                       # CREATE THIS FOLDER
    └── (place your .mp4 clips here)
```

**Create the `raw` folder:**

#### Windows:
```bash
mkdir raw
```

#### macOS/Linux:
```bash
mkdir raw
```

Or simply create it using your file explorer.

---

## ✂️ Raw Clip Naming Convention

**CRITICAL:** Each raw clip MUST follow this exact naming pattern:

```
<videoID>_<label>_<clipNumber>.mp4
```

### Naming Rules:

1. **videoID:** The original YouTube video ID or any unique identifier
2. **label:** Must be EXACTLY one of these four:
   - `safe`
   - `unsafe_audio`
   - `unsafe_video`
   - `unsafe_both`
3. **clipNumber:** A sequential number (e.g., 001, 002, 003)
4. Use **underscores** (`_`) to separate parts
5. File extension must be `.mp4`

### ✅ Valid Examples:

```
nAJIQgfpT2g_safe_001.mp4
Abc123_unsafe_audio_002.mp4
Pqrs456_unsafe_video_010.mp4
Xyz789_unsafe_both_003.mp4
video001_safe_001.mp4
```

### ❌ Invalid Examples:

```
clip1.mp4                          # Missing label
safe_video.mp4                     # Missing videoID
nAJIQgfpT2g-safe-001.mp4          # Wrong separator (use underscore)
Abc123_bad_audio_001.mp4          # Invalid label
video.avi                          # Wrong format (must be .mp4)
```

### Why This Matters:

The script uses the filename to:
- Detect the label automatically
- Extract the video ID
- Organize files into correct folders
- Create metadata entries

**If a file doesn't follow this convention, it will be skipped with a warning.**

---

## ▶️ How to Run

Once everything is set up:

1. **Place your raw .mp4 clips in the `raw/` folder**

2. **Open terminal in the project directory**

3. **Run the script:**

   ```bash
   python process_dataset.py
   ```

   Or on some systems:
   ```bash
   python3 process_dataset.py
   ```

### What Happens During Processing:

```
Processing: nAJIQgfpT2g_safe_001.mp4
Processing: Abc123_unsafe_audio_002.mp4
Processing: Xyz789_unsafe_video_003.mp4
...

✅ Metadata updated at processed/metadata.csv

📊 Dataset Label Distribution:
  safe: 420 clips (62.34%)
  unsafe_audio: 150 clips (21.64%)
  unsafe_video: 80 clips (11.54%)
  unsafe_both: 24 clips (4.48%)
  Total: 674 clips
```

### Processing Time:

- **Per clip:** Approximately 5-15 seconds (depending on your hardware)
- **100 clips:** About 8-25 minutes
- **1000 clips:** About 1.5-4 hours

**Tip:** You can stop the process anytime (Ctrl+C) and resume later. Already processed clips will be skipped automatically.

---

## 📂 Understanding the Output

After processing, your folder structure will look like this:

```
BanglaGuard-Dataset-Preprocessor/
│
├── process_dataset.py
│
├── raw/                                    # Your original clips (unchanged)
│   ├── nAJIQgfpT2g_safe_001.mp4
│   ├── Abc123_unsafe_audio_002.mp4
│   └── ...
│
└── processed/                              # NEW - Created by script
    │
    ├── video/                              # Processed video clips
    │   ├── safe/
    │   │   └── nAJIQgfpT2g_safe_001.mp4
    │   ├── unsafe_audio/
    │   │   └── Abc123_unsafe_audio_002.mp4
    │   ├── unsafe_video/
    │   └── unsafe_both/
    │
    ├── audio/                              # Extracted audio files
    │   ├── safe/
    │   │   └── nAJIQgfpT2g_safe_001.wav
    │   ├── unsafe_audio/
    │   │   └── Abc123_unsafe_audio_002.wav
    │   ├── unsafe_video/
    │   └── unsafe_both/
    │
    └── metadata.csv                        # Complete dataset metadata
```

### File Specifications:

**Processed Videos (`processed/video/`):**
- Resolution: 224×224 pixels
- Frame Rate: 22 fps
- Duration: 3.0 seconds (±0.05s)
- Codec: H.264 (libx264)
- Audio: AAC, mono, 16 kHz

**Extracted Audio (`processed/audio/`):**
- Format: WAV (uncompressed)
- Sample Rate: 16,000 Hz
- Channels: Mono (1 channel)
- Duration: 3.0 seconds (padded if shorter)
- Bit Depth: 16-bit PCM

---

## 📊 Metadata CSV Format

The `processed/metadata.csv` file contains one row per processed clip:

| Column | Description | Example |
|--------|-------------|---------|
| `filename` | Base filename without extension | `nAJIQgfpT2g_safe_001` |
| `video_id` | Extracted video identifier | `nAJIQgfpT2g` |
| `label` | Content classification | `safe` |
| `video_path` | Path to processed video | `processed/video/safe/nAJIQgfpT2g_safe_001.mp4` |
| `audio_path` | Path to extracted audio | `processed/audio/safe/nAJIQgfpT2g_safe_001.wav` |

### Example CSV Content:

```csv
filename,video_id,label,video_path,audio_path
nAJIQgfpT2g_safe_001,nAJIQgfpT2g,safe,processed/video/safe/nAJIQgfpT2g_safe_001.mp4,processed/audio/safe/nAJIQgfpT2g_safe_001.wav
Abc123_unsafe_audio_002,Abc123,unsafe_audio,processed/video/unsafe_audio/Abc123_unsafe_audio_002.mp4,processed/audio/unsafe_audio/Abc123_unsafe_audio_002.wav
```

### Loading in Python:

```python
import pandas as pd

# Load metadata
df = pd.read_csv('processed/metadata.csv')

# Filter by label
safe_clips = df[df['label'] == 'safe']

# Get all video paths
video_paths = df['video_path'].tolist()
```

---

## 🔄 Re-running & Incremental Processing

The script is designed to handle multiple runs efficiently:

### Behavior on Re-run:

1. **Already processed clips are skipped** (checks `metadata.csv`)
2. **New clips are processed and appended** to existing metadata
3. **Existing files are not overwritten or reprocessed**

### Example Workflow:

**First Run:**
```bash
python process_dataset.py
# Processes all 100 clips in raw/
```

**Add More Clips:**
```bash
# Add 50 new clips to raw/
python process_dataset.py
# Only processes the 50 new clips (skips the original 100)
```

### Console Output for Skipped Files:

```
Skipping already processed: nAJIQgfpT2g_safe_001.mp4
Skipping already processed: Abc123_unsafe_audio_002.mp4
Processing: NewClip_safe_101.mp4
...
```

### To Reprocess Everything:

If you need to start fresh:

1. Delete the `processed/` folder
2. Run the script again

```bash
# Windows
rmdir /s processed

# macOS/Linux
rm -rf processed/

# Then run
python process_dataset.py
```

---

## ⚙️ Configuration Options

You can customize the processing by editing the configuration section at the top of `process_dataset.py`:

```python
# ====== CONFIG ======
RAW_DIR = "raw"                    # Input folder name
OUT_ROOT = "processed"             # Output folder name
CLIP_DURATION = 3.0                # Target duration in seconds
RESOLUTION = "224:224"             # Output resolution (width:height)
FPS = 22                           # Frames per second
AUDIO_RATE = 16000                 # Audio sample rate in Hz
DURATION_TOLERANCE = 0.05          # Acceptable duration variance (±0.05s)
# ====================
```

### Common Customizations:

**Change Resolution:**
```python
RESOLUTION = "256:256"  # For 256×256 videos
```

**Change Frame Rate:**
```python
FPS = 30  # For 30 fps videos
```

**Change Audio Sample Rate:**
```python
AUDIO_RATE = 22050  # For 22.05 kHz audio
```

**Change Clip Duration:**
```python
CLIP_DURATION = 5.0  # For 5-second clips
```

**Note:** After changing configuration, you should reprocess all clips or only process new ones with the new settings.

---

## 🛠️ Troubleshooting

### Problem: `ffmpeg: command not found`

**Cause:** FFmpeg is not installed or not in system PATH

**Solution:**
1. Follow the [Step 2: Install FFmpeg](#step-2-install-ffmpeg) section carefully
2. Make sure you added FFmpeg to PATH (Windows users especially)
3. Close and reopen your terminal after installation
4. Test by typing: `ffmpeg -version`

---

### Problem: `ModuleNotFoundError: No module named 'pandas'`

**Cause:** Pandas library is not installed

**Solution:**
```bash
pip install pandas
# or
pip3 install pandas
```

---

### Problem: `⚠️ Could not detect label for [filename], skipping.`

**Cause:** Filename doesn't follow the naming convention

**Solution:**
Rename your file to follow the pattern: `<videoID>_<label>_<number>.mp4`

Valid labels: `safe`, `unsafe_audio`, `unsafe_video`, `unsafe_both`

**Example:**
- ❌ `myvideo.mp4`
- ✅ `myvideo_safe_001.mp4`

---

### Problem: `⚠️ VIDEO not 3s: [filename] is X.XXs`

**Cause:** The input video is shorter or longer than 3 seconds

**Solution:**
- The script tries to handle this automatically (trim or pad)
- If you see many warnings, check your source clips
- Consider manually trimming videos to exactly 3 seconds before processing

---

### Problem: Processing is very slow

**Possible Causes & Solutions:**

1. **Large video files:**
   - Compress raw videos before processing
   - Use lower quality source files

2. **Low RAM:**
   - Close other applications
   - Process clips in smaller batches

3. **Hard drive speed:**
   - Use SSD if available
   - Avoid processing from external drives

---

### Problem: Script crashes with "Permission denied"

**Cause:** Insufficient file permissions

**Solution:**

**Windows:**
- Run Command Prompt as Administrator
- Check folder permissions

**macOS/Linux:**
```bash
# Make script executable
chmod +x process_dataset.py

# Fix folder permissions
chmod -R 755 raw/ processed/
```

---

### Problem: Videos play but audio is missing

**Cause:** Audio extraction failed for some clips

**Solution:**
1. Check if raw video has audio track
2. Try: `ffprobe raw/your_video.mp4` to inspect streams
3. Some videos may not have audio (expected for some clips)

---

### Problem: Output folders not created

**Cause:** Script doesn't have write permissions

**Solution:**
- Ensure you're running the script from the correct directory
- Check folder permissions
- Try running terminal as administrator (Windows)

---

## 💡 Best Practices

### Before Processing:

1. **Backup Your Raw Clips**
   - Keep a copy of original files elsewhere
   - The script doesn't modify raw files, but it's good practice

2. **Verify Naming Convention**
   - Double-check all filenames before processing
   - Use a bulk rename tool if needed

3. **Test with Small Batch**
   - Process 5-10 clips first to verify everything works
   - Check output quality before processing entire dataset

### During Processing:

1. **Monitor Console Output**
   - Watch for warnings about duration or labels
   - Note any skipped files

2. **Don't Close Terminal**
   - Let the script complete fully
   - If you must stop, use Ctrl+C (you can resume later)

### After Processing:

1. **Verify Metadata**
   ```python
   import pandas as pd
   df = pd.read_csv('processed/metadata.csv')
   print(df['label'].value_counts())  # Check distribution
   print(len(df))  # Check total count
   ```

2. **Spot Check Quality**
   - Randomly open some processed videos
   - Verify resolution and duration
   - Check audio sync

3. **Check Class Balance**
   - Review the distribution printed by the script
   - Collect more clips for underrepresented classes if needed

### Dataset Organization Tips:

1. **Keep Track of Source Videos**
   - Maintain a separate spreadsheet with YouTube URLs
   - Note timestamp ranges for each clip

2. **Document Labeling Criteria**
   - Write down what qualifies as each label
   - Ensure consistency across dataset

3. **Version Your Dataset**
   - Keep separate folders for different dataset versions
   - Example: `processed_v1/`, `processed_v2/`

---

## 📜 License

This project is released under the **MIT License**.

You are free to:
- Use the software for any purpose
- Modify the source code
- Distribute copies
- Use it in your research or commercial projects

**Attribution:** While not required, citing this work in academic papers is appreciated.

---

## 📄 Citation

If you use this tool in your research, please consider citing:

```bibtex
@misc{banglaguard2024,
  title={BanglaGuard: A Multimodal Deep Learning Approach for Audio-Visual Detection and Classification of Unsafe Content in Bangla YouTube Kids Videos},
  author={[Your Name]},
  year={2024},
  url={https://github.com/mirzanaeembeg/BanglaGuard-Dataset-Preprocessor}
}
```

---

## 📧 Contact

**Project Maintainer:** [Your Name]

For questions, issues, or contributions:
- **GitHub Issues:** [Create an issue](https://github.com/mirzanaeembeg/BanglaGuard-Dataset-Preprocessor/issues)
- **Email:** [Your Email]
- **Research Project:** [Your Institution/Department]

---

## 🤝 Contributing

Contributions are welcome! If you'd like to improve this tool:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

### Ideas for Contributions:
- Support for additional video formats (AVI, MOV)
- Multi-threaded processing for faster execution
- GUI interface for non-technical users
- Additional validation checks
- Progress bar for long processing jobs

---

## ⭐ Star This Repository

If you find this tool helpful, please consider giving it a star on GitHub! It helps others discover the project and motivates continued development.

---

**Last Updated:** October 2024  
**Version:** 1.0.0  
**Tested On:** Windows 10/11, macOS Monterey+, Ubuntu 20.04+
