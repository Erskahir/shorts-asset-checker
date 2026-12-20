import os
import sys

# Recommended limits for fast local Shorts rendering
MAX_GLB_SIZE_MB = 25
ALLOWED_AUDIO = (".wav", ".mp3")
ALLOWED_VIDEO = (".mp4", ".mov")


def scan_project(folder_path):
  if not os.path.isdir(folder_path):
    print(f"Error: Folder not found -> {folder_path}")
    return

  print(f"\nScanning project folder: {folder_path}\n" + "-" * 45)
  glb_files, audio_files, video_files, warnings = [], [], [], []

  for root, _, files in os.walk(folder_path):
    for name in files:
      full_path = os.path.join(root, name)
      size_mb = os.path.getsize(full_path) / (1024 * 1024)
      ext = os.path.splitext(name)[1].lower()

      if ext == ".glb":
        glb_files.append((name, size_mb))
        if size_mb > MAX_GLB_SIZE_MB:
          warnings.append(
              f"Large GLB ({size_mb:.1f} MB): {name} (consider optimizing"
              " textures to 2K)"
          )
      elif ext in ALLOWED_AUDIO:
        audio_files.append((name, size_mb))
      elif ext in ALLOWED_VIDEO:
        video_files.append((name, size_mb))

  print(f"GLB Models  : {len(glb_files)}")
  for name, sz in glb_files:
    print(f"  - {name} ({sz:.2f} MB)")

  print(f"\nAudio Files : {len(audio_files)}")
  for name, sz in audio_files:
    print(f"  - {name} ({sz:.2f} MB)")

  print(f"\nVideo Files : {len(video_files)}")
  for name, sz in video_files:
    print(f"  - {name} ({sz:.2f} MB)")

  if warnings:
    print("\nWarnings:")
    for w in warnings:
      print(f"  [!] {w}")
  else:
    print("\nStatus: All assets look clean and within size limits.")


if __name__ == "__main__":
  target = sys.argv[1] if len(sys.argv) > 1 else "."
  scan_project(target)
