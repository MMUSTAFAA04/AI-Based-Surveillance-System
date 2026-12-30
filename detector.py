from ultralytics import YOLO
import cv2
import sqlite3
from datetime import datetime

# Load YOLO model
model = YOLO("yolov8n.pt")

# Connect to SQLite Database
con = sqlite3.connect("logs.db", check_same_thread=False)
cur = con.cursor()

# Create table if not exists
cur.execute("""
CREATE TABLE IF NOT EXISTS detections(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    object TEXT,
    time TEXT
)
""")
con.commit()


def gen_frames():
    cap = cv2.VideoCapture(0)

    while True:
        success, frame = cap.read()
        if not success:
            break

        # Get YOLO results
        results = model(frame)

        for r in results:
            for box in r.boxes:

                cls = int(box.cls[0])
                label = model.names[cls]
                conf = float(box.conf[0])

                # 👉 Log EVERYTHING (not only person)
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                cur.execute(
                    "INSERT INTO detections(object, time) VALUES(?, ?)",
                    (label, timestamp)
                )
                con.commit()

                # Draw detection box
                x1, y1, x2, y2 = box.xyxy[0]
                cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
                cv2.putText(frame, f"{label} {conf:.2f}", (int(x1), int(y1) - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

        # Return frame to browser
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
