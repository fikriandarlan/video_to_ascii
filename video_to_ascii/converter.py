#!/usr/bin/env python3
import os
import sys
import time
import cv2
from PIL import Image
import numpy as np
import platform

def interpolate_frames(frame1, frame2, factor):
    if frame1 is None or frame2 is None:
        return frame1 if frame1 is not None else frame2
    return cv2.addWeighted(frame1, 1 - factor, frame2, factor, 0)

def frame_to_ascii(frame, width=80):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    height, width_orig = gray.shape
    aspect_ratio = height / width_orig
    new_height = int(aspect_ratio * width * 0.43)
    resized = cv2.resize(gray, (width, new_height))
    img = Image.fromarray(resized)
    chars = " .:-=+*#%@"
    pixels = list(img.getdata())
    char_length = len(chars)
    ascii_str = ''.join([chars[min(pixel * char_length // 256, char_length - 1)] for pixel in pixels])
    ascii_img = '\n'.join([ascii_str[i:i+width] for i in range(0, len(ascii_str), width)])
    return ascii_img

def clear_screen():
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

def play_video(video_path, max_duration=20, ascii_width=80):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"[!] Error: Tidak bisa membuka video {video_path}")
        return False

    original_fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    video_duration = frame_count / original_fps if original_fps > 0 else 0

    print("=" * 60)
    print("🎬 VIDEO TO ASCII CONVERTER")
    print("=" * 60)
    print(f"📹 File: {video_path}")
    print(f"⚡ FPS: {original_fps:.2f}")
    print(f"🎞️ Frame: {frame_count}")
    print(f"⏱️ Durasi: {video_duration:.2f} detik")
    print(f"🎨 Lebar ASCII: {ascii_width}")
    print(f"⏲️ Maks durasi tayang: {max_duration} detik")
    print("=" * 60)
    print("\nMemulai dalam 3 detik... Tekan Ctrl+C untuk berhenti")
    time.sleep(3)

    frame_duration = 1.0 / original_fps if original_fps > 0 else 0.033
    start_time = time.time()
    frame_count_played = 0

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            elapsed = time.time() - start_time
            if elapsed > max_duration:
                break
            ascii_art = frame_to_ascii(frame, ascii_width)
            clear_screen()
            print(ascii_art)
            progress = min(100, (elapsed / max_duration) * 100)
            print(f"\n⏳ Progress: {progress:.1f}% | Frame: {frame_count_played}")
            time.sleep(frame_duration)
            frame_count_played += 1
    except KeyboardInterrupt:
        print("\n\n[INFO] Dihentikan user")
    cap.release()
    print(f"\n✅ Selesai! {frame_count_played} frame ditampilkan")
    return True

if __name__ == "__main__":
    # Untuk testing langsung
    if len(sys.argv) > 1:
        play_video(sys.argv[1])
    else:
        print("Usage: python -m video_to_ascii.converter <video_file>")