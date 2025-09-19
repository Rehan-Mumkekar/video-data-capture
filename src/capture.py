import cv2
import time
import os
import csv
from datetime import datetime

# Paths
VIDEO_DIR = "../data/videos"
METADATA_FILE = "../data/metadata.csv"

os.makedirs(VIDEO_DIR, exist_ok=True)

def record_video(duration=5):
    cap = cv2.VideoCapture(0)  # 0 = default webcam

    if not cap.isOpened():
        print("Error: Cannot access camera")
        return

    # Video filename
    start_time = datetime.now()
    filename = f"video_{start_time.strftime('%Y%m%d_%H%M%S')}.avi"
    filepath = os.path.join(VIDEO_DIR, filename)

    # Define codec & create VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter(filepath, fourcc, 20.0, (640, 480))

    print(f"Recording started: {filename}")
    start = time.time()

    while int(time.time() - start) < duration:
        ret, frame = cap.read()
        if not ret:
            break
        out.write(frame)
        cv2.imshow('Recording', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    out.release()
    cv2.destroyAllWindows()

    end_time = datetime.now()
    duration_sec = (end_time - start_time).seconds

    # Save metadata
    with open(METADATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([filename, start_time, end_time, duration_sec])

    print(f"Recording saved: {filepath}")
    print(f"Metadata logged: {METADATA_FILE}")

if __name__ == "__main__":
    record_video(duration=5)  # Record for 5 seconds
