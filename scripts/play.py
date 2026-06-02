#!/usr/bin/env python3
import sys
import os

# Tambahkan path root agar bisa import package video_to_ascii
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from video_to_ascii import play_video

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/play.py <video_file> [max_duration] [ascii_width]")
        print("Example: python scripts/play.py video.mp4 20 80")
        sys.exit(1)
    video = sys.argv[1]
    dur = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    width = int(sys.argv[3]) if len(sys.argv) > 3 else 80
    play_video(video, dur, width)