cat > README.md << 'EOF'
# 40 Yard Liar 🏈

**Test Fast, Play Faster.**

A computer vision pipeline that watches raw football game film, tracks a player's movement, and calculates their real-world running speed — built to expose inflated combine numbers using nothing but game tape and code.

Part of the Coach2Cloud journey — one football coach's transition into cloud engineering and computer vision, built one rep at a time.

---

## What It Does

1. **Detects** players in raw football film using YOLOv8
2. **Tracks** a single player's position across every frame of a play
3. **Converts** pixel movement into real-world yards using homography (camera perspective to top-down field coordinates)
4. **Calculates** running speed (MPH) from that real-world position data
5. **Outputs** an annotated video with the player's name and tracking box overlaid on the full play

## Screenshots

**Multi-player detection (YOLOv8):**
![All-22 detection](images/all22-detection.png)

**Single player tracked and labeled through full run:**
![T. Roberts tracked](images/single-player-tracking.png)

---

## Tech Stack

- **Python** — glue for the full pipeline
- **YOLOv8 (Ultralytics)** — player detection
- **OpenCV** — video processing, manual position marking, homography math
- **NumPy** — coordinate transforms
- **DeepSORT** — evaluated for multi-object tracking; pivoted to manual position marking for tracking accuracy on this MVP
- **yt-dlp** — game film acquisition

---

## Current Status: MVP In Progress

**Working:**
- Player detection on raw game film
- Manual frame-by-frame position tracking (accurate, verified by hand)
- Homography-based pixel-to-yard conversion
- Speed calculation pipeline
- Video overlay — labeled box follows the player through the entire play

**Known issue (actively being worked):**
- Field calibration accuracy — a few manually-clicked reference points introduce enough pixel error to occasionally skew top-speed readings higher than realistic. Averaging speed over multi-frame windows instead of frame-to-frame significantly reduced this, but calibration precision is the next fix.

This is documented here on purpose. Debugging a real computer vision pipeline, not just running one that already works, is the actual skill being built.

---

## Why This Project Exists

Most scouting numbers (40 times, top speed) come from controlled combine settings. This project asks what a player's real speed looks like in an actual football game, using only public game film and open-source computer vision tools.

No expensive tracking chips. No professional camera rigs. Just film, Python, and a lot of debugging.

---

## Roadmap

- Fix remaining calibration outliers for a fully accurate top-speed number
- Overlay live MPH readout on video, not just player name/box
- Automate multi-player tracking without manual clicking
- Deploy to AWS (S3 for film storage, SageMaker for training/inference)
- Expand to multiple camera angles and plays

---

*Built by Mike Winslow — Coach2Cloud*
