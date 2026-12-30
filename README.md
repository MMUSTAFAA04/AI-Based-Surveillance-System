# AI-Based-Surveillance-System
# AI Surveillance System with Real-Time Alerts

An AI-powered surveillance application that uses computer vision and deep learning to monitor video streams, detect objects, identify suspicious activity indicators, and generate real-time alerts. The system aims to reduce manual monitoring efforts by automating video analysis and maintaining a record of detected events.

## Overview

Traditional surveillance systems primarily depend on human operators to continuously monitor camera feeds. This can lead to missed events, delayed responses, and increased monitoring costs.

The **AI Surveillance System with Real-Time Alerts** addresses these challenges using OpenCV and YOLOv8 to process video streams, detect objects, identify motion, capture detection snapshots, and notify users when relevant activity is detected.

## Objectives

- Automate video surveillance using artificial intelligence.
- Detect humans and other objects in real time.
- Identify motion and changes in video frames.
- Generate alerts when detection events occur.
- Capture and store images of detected events.
- Maintain timestamp-based detection logs.
- Reduce dependency on continuous manual monitoring.

## Key Features

1. **Real-Time Video Monitoring:** Captures live video through a connected webcam or supported camera.
2. **AI-Based Object Detection:** Uses YOLOv8 to detect and classify objects in video frames.
3. **Motion Detection:** Identifies movement by comparing consecutive video frames.
4. **Detection Snapshots:** Automatically saves images when detection events occur.
5. **Email Notifications:** Sends email alerts when configured detection conditions are triggered.
6. **Sound Alerts:** Generates an audible notification using the system's sound capabilities.
7. **Detection Logging:** Records timestamps, detected object names, and confidence scores in a CSV file.
8. **Alert Cooldown:** Uses a 10-second cooldown to prevent excessive repeated alerts.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| OpenCV | Video capture and image processing |
| YOLOv8 | AI-based object detection |
| Ultralytics | YOLO model integration |
| CSV | Detection record storage |
| SMTP / Email | Email notifications |
| Winsound | Audio alerts |
| Streamlit (optional) | Live monitoring dashboard |

## System Architecture

```text
        Camera / Webcam
               |
               v
        Video Frame Capture
               |
               v
       OpenCV Processing
               |
               v
        Motion Detection
               |
               v
       YOLOv8 Object Detection
               |
               v
       Detection Evaluation
               |
        +------+------+
        |             |
        v             v
  Save Snapshot   Generate Alert
        |             |
        v             v
  Detection Log   Email / Sound
        |
        v
  Monitoring Dashboard
```

## Project Structure

```text
AI-Surveillance-System/
│
├── ai_surveillance_main.py
├── email_alert.py
├── logger.py
├── live_dashboard.py
│
├── snapshots/
│   └── alert_YYYYMMDD_HHMMSS.jpg
│
├── detection_log.csv
├── yolov8n.pt
├── requirements.txt
└── README.md
```

*Note: `live_dashboard.py` is an optional dashboard module.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd AI-Surveillance-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install opencv-python ultralytics
```

Install any additional dependencies required by the email and dashboard modules.

### 4. Configure email notifications

Configure the sender email, recipient email, and SMTP credentials in `email_alert.py`.

Use environment variables or an application password rather than hardcoding email credentials.

### 5. Run the application

```bash
python ai_surveillance_main.py
```

Press `q` to stop the live surveillance session.

## Detection Logging

The application maintains a CSV-based detection log.

Example:

| Timestamp | Object | Confidence |
|---|---|---|
| 2026-12-30 10:30:00 | person | 0.94 |
| 2026-12-30 10:30:15 | car | 0.89 |
| 2026-12-30 10:31:00 | person | 0.97 |

The actual values depend on the detected objects and model predictions.

## Applications

- Offices and commercial buildings
- Industrial facilities
- Warehouses and storage facilities
- Educational institutions
- Parking areas
- Restricted-access monitoring environments

## Future Enhancements

- Multiple-camera surveillance support.
- Advanced object tracking.
- Face recognition with appropriate authorization.
- Behavioural anomaly detection.
- Cloud-based event storage.
- Mobile application notifications.
- Advanced analytics and monitoring dashboard.
- Integration with IoT-based security devices.

## Limitations

- Detection accuracy depends on lighting, camera quality, and environmental conditions.
- A compatible camera and sufficient computing resources are required.
- Object detection does not independently establish malicious intent.
- Email notifications require proper SMTP configuration.

## Contributors

- [Contributor Name]
- [Contributor Name]
- [Contributor Name]

## License

This project is developed for academic and educational purposes. Add an appropriate open-source license before distributing the source code.

---

**AI Surveillance System with Real-Time Alerts**  
*Smarter Monitoring. Faster Detection. Intelligent Security.*
