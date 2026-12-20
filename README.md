# shorts-asset-checker

A lightweight Python CLI utility to scan and validate local assets (`.glb` 3D models, voiceover audio, and video clips) for vertical 1080×1920 Shorts production workflows (Three.js, Remotion, Blender, etc.).

## Features
- Scans project directories recursively for `.glb`, `.wav`, `.mp3`, `.mp4`, and `.mov` assets.
- Reports file counts and sizes in MB.
- Flags oversized `.glb` files (> 25 MB) that may slow down real-time rendering.
- Zero external dependencies (uses Python standard library only).

## Usage
```bash
python check_assets.py "path/to/your/project"

