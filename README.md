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

- Python 3.11 or 3.12 (required by the pinned MediaPipe version)
- OpenCV
- MediaPipe
- NumPy
- matplotlib
- pandas

## Quick start

From PowerShell in the project root, create and activate a Python 3.11
environment, then install the pinned dependencies:

```powershell
py -3.11 -m venv .venv-posevision
.\.venv-posevision\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Run the desktop version from the activated environment:

```powershell
python -m src.main
```

Run the automated tests from the project root with either command:

```powershell
python -m pytest -q
pytest -q
```

In VS Code, select `.venv-posevision\Scripts\python.exe` as the workspace
interpreter so the application uses the pinned dependencies.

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
