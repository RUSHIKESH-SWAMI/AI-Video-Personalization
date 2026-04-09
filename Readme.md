# 🎬 AI Video Personalization Pipeline

## 🚀 Overview

This project builds an **end-to-end video personalization pipeline** that dynamically modifies video content based on a target name detected from speech transcripts.

It processes an input video, identifies the timestamp of a specific word (e.g., a person's name), and generates a **personalized video stream** with adaptive bitrate streaming (HLS).

---

## 🧠 Key Idea

The system:

* Detects a **target keyword** from transcript data (`input.json`)
* Splits the video into segments:

  * Before the target word
  * Target word segment (personalized clip)
  * After the target word
* Reassembles the video with **customized insertion**
* Generates **multi-resolution streaming outputs (360p, 720p)**
* Creates a **master playlist for adaptive streaming**

---

## 🛠️ Tech Stack

* **Python** (Core logic)
* **FFmpeg / FFprobe** (Video processing & transcoding)
* **HLS (HTTP Live Streaming)** for adaptive bitrate streaming

---

## ✨ Features

* 🎯 Word-level timestamp extraction from transcript
* ✂️ Precise video segmentation using FFmpeg
* 🎥 Resolution scaling and transcoding
* 🔄 Personalized clip insertion
* 📡 HLS stream generation (`.m3u8`, `.ts`)
* ⚡ Adaptive bitrate streaming (360p / 720p)
* 🧩 Fully automated pipeline (no manual steps)

---

## 📁 Project Structure

```
ai-video-personalization/
│
├── main.py
├── requirements.txt
├── README.md
└── sample_input.json   (optional)
```

---

## ⚙️ Requirements

### 1. Python

* Python 3.x

### 2. FFmpeg (Required)

Install FFmpeg on your system:

#### Ubuntu:

```
sudo apt update
sudo apt install ffmpeg
```

#### Verify installation:

```
ffmpeg -version
ffprobe -version
```

---

## ▶️ How to Run

1. Clone the repository:

```
git clone <your-repo-url>
cd ai-video-personalization
```

2. Place input files:

* `input.mp4` → source video
* `input.json` → transcript with word timestamps

3. Run the script:

```
python main.py
```

---

## 📤 Output

The pipeline generates:

### 🎞️ Video Outputs

* `final_360.mp4`
* `final_720.mp4`

### 📡 HLS Streaming Files

* `360.m3u8`
* `720.m3u8`
* `master.m3u8`

### 🎬 Segments

* `.ts` segment files for streaming

---

## 📺 Adaptive Streaming

The `master.m3u8` file enables:

* Automatic switching between **360p and 720p**
* Smooth playback based on network speed

---

## 🧪 Sample Use Case

Personalized greeting video:

* Input: “Happy Birthday, *Purushotam*”
* Output: Video where the name segment is dynamically modified

---

## ⚠️ Notes

* Do **not upload generated video files** (`.mp4`, `.ts`, `.m3u8`) to GitHub
* These files are large and auto-generated
* Only push source code and configuration files

---

## 🚀 Future Improvements

* CLI support (`--name`, `--input`)
* API integration (Django / FastAPI)
* Real-time personalization
* Direct Whisper integration (no JSON dependency)

