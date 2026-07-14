# Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Webcam/Camera
- Windows, macOS, or Linux

## Step-by-Step Installation

### 1. Clone the Repository

```bash
git clone https://github.com/RavatShubh/Face_Recognition_based_Access_Control.git
cd Face_Recognition_based_Access_Control
```

### 2. Create Virtual Environment (Optional but Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `opencv-python` - Computer vision library
- `scikit-learn` - Machine learning library
- `numpy` - Numerical computing
- `joblib` - Model serialization
- `Pillow` - Image processing

### 4. Verify Installation

```bash
python -c "import cv2; import sklearn; print('Installation successful!')"
```

## Troubleshooting

### Issue: ModuleNotFoundError

**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Issue: Camera Not Detected

**Solution:**
- Check if another application is using your camera
- Try restarting the application
- Update camera drivers on your system

### Issue: OpenCV Installation Fails

**Windows:**
```bash
pip install opencv-python --no-cache-dir
```

**macOS:**
```bash
pip install opencv-python
# If fails, try: brew install opencv
```

### Issue: Out of Memory During Training

**Solution:**
Reduce the number of face samples or use images with lower resolution.

## Running the Application

```bash
python face_lock_ui.py
```

The GUI window should open showing the main menu.

## First Run Setup

1. Enter a username
2. Click "Add New User"
3. Position yourself in front of the camera
4. The system will capture 10 face images
5. Press 'Q' to stop early if needed
6. Model training will begin automatically
7. Once complete, you can test face recognition

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **CPU** | Intel i5 / AMD Ryzen 5 | Intel i7 / AMD Ryzen 7 |
| **RAM** | 4 GB | 8 GB |
| **GPU** | Not required | NVIDIA CUDA-enabled |
| **Storage** | 500 MB | 1 GB |
| **Camera** | 480p | 1080p |

## Performance Tips

1. **Good Lighting**: Ensure adequate lighting for better face detection
2. **Camera Distance**: Stay 30-60 cm away from camera
3. **Face Angle**: Keep face straight toward camera
4. **Model Retraining**: More users = longer training time
5. **Storage**: Keep models directory on fast SSD for better performance

## Uninstallation

```bash
# Deactivate virtual environment (if used)
deactivate

# Remove project folder
rm -r Face_Recognition_based_Access_Control
```

## Getting Help

- Check console output for error messages
- Review the README.md file
- Open an issue on GitHub: [GitHub Issues](https://github.com/RavatShubh/Face_Recognition_based_Access_Control/issues)
