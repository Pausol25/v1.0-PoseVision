# PoseVision

Initial base for a computer vision project focused on pose estimation, geometry and body exercises.

## Goal

Build a modular, scalable architecture that progressively incorporates:

- MediaPipe Pose
- OpenCV
- NumPy
- matplotlib for charts
- pandas for statistics
- exercises and movement analysis

## Proposed structure

```text
src/
    camera/
    vision/
        pose/
        geometry/
        exercises/
    ui/
    analytics/
    utils/
    main.py
```

## Core technologies

- Python 3.11+
- OpenCV
- MediaPipe
- NumPy
- matplotlib
- pandas

## Quick start

1. Create a virtual environment
2. Install the dependencies from requirements.txt
3. Run the desktop version:

```bash
python -m src.main
```

## Using the phone camera

The phone and the computer must be connected to the same Wi-Fi network. Start the
web server from the project directory:

```bash
python -m src.web.server
```

The console will show an address such as `http://192.168.1.25:8000`. Open it in
the phone's browser and tap **Activar cámara** (Enable camera). The phone captures
the video and the computer runs the pose detection; nothing is sent outside the
local network.

Mobile browsers may require HTTPS to grant camera access. If that happens, the
server accepts a PEM certificate and key:

```bash
python -m src.web.server --certfile certificate.pem --keyfile key.pem
```

Accept the certificate in the browser and open the `https://` address that is
shown. If Windows asks about the firewall, allow access on private networks so
the phone can connect.
