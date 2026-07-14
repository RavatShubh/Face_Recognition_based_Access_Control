# Technical Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────┐
│         Face Recognition AppLock System                 │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │           User Interface (Tkinter)               │  │
│  │  - Main Menu                                     │  │
│  │  - Registration Window                           │  │
│  │  - Recognition Window                            │  │
│  │  - Vault Window                                  │  │
│  └──────────────────────────────────────────────────┘  │
│                      ↓                                 │
│  ┌──────────────────────────────────────────────────┐  │
│  │     Computer Vision Pipeline (OpenCV)            │  │
│  │  - Real-time Video Capture                       │  │
│  │  - Face Detection (Haar Cascade)                 │  │
│  │  - Face Extraction & Preprocessing               │  │
│  └──────────────────────────────────────────────────┘  │
│                      ↓                                 │
│  ┌──────────────────────────────────────────────────┐  │
│  │    Machine Learning Pipeline (scikit-learn)      │  │
│  │  - Feature Extraction (Pixel Flattening)         │  │
│  │  - Feature Scaling (StandardScaler)              │  │
│  │  - Classification (Logistic Regression)          │  │
│  │  - Confidence Scoring                            │  │
│  └──────────────────────────────────────────────────┘  │
│                      ↓                                 │
│  ┌──────────────────────────────────────────────────┐  │
│  │        Storage & File Management                 │  │
│  │  - User Face Samples (faces/)                    │  │
│  │  - Trained Models (models/)                      │  │
│  │  - User Vaults (private_files/)                  │  │
│  └──────────────────────────────────────────────────┘  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## Component Architecture

### 1. User Interface Layer (face_lock_ui.py)

**Responsibilities:**
- Display main menu
- Handle user input
- Show real-time video feed
- Display file vault

**Key Classes/Functions:**
```python
def add_new_user()          # Registration workflow
def recognize_user()        # Recognition workflow
def open_vault(username)    # Vault management
def capture_user_images()   # Face capture
def refresh_file_list()     # File management
```

**Tkinter Widgets:**
- `Tk()` - Main root window
- `Toplevel()` - Vault window
- `Entry()` - Username input
- `Button()` - Action triggers
- `Listbox()` - File list display
- `filedialog` - File selection

### 2. Computer Vision Layer (OpenCV)

**Face Detection Pipeline:**
```
Raw Frame (BGR)
    ↓
Convert to Grayscale
    ↓
Haar Cascade Classifier
    ↓
Face Regions (x, y, w, h)
    ↓
Extract & Resize to 46×56
    ↓
Preprocessed Face Image
```

**Key Operations:**
```python
cv2.VideoCapture(0)                    # Open webcam
cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # Grayscale conversion
haarcascade_frontalface_default.xml    # Face detector
cv2.resize(face, (46, 56))            # Standardize size
```

### 3. Machine Learning Layer (scikit-learn)

**Training Pipeline:**

```
Raw Face Images (46×56 grayscale)
    ↓
Flatten to 1D: (2576 features)
    ↓
StandardScaler Normalization
    ↓
Train-Test Split (80/20)
    ↓
Logistic Regression Training
    ↓
Model Evaluation & Metrics
    ↓
Save: face_classifier.pkl, scaler.pkl, label_map.pkl
```

**Recognition Pipeline:**

```
Real-time Face Detection
    ↓
Extract Face Region
    ↓
Resize & Flatten (2576 features)
    ↓
Scale Features (using saved scaler)
    ↓
Logistic Regression Prediction
    ↓
Confidence Score Calculation
    ↓
Threshold Check (> 85%)
    ↓
Grant/Deny Access
```

**Model Details:**

| Component | Configuration |
|-----------|---|
| **Classifier** | LogisticRegression |
| **Solver** | lbfgs |
| **Multi-class** | multinomial |
| **Max Iterations** | 1000 |
| **Feature Scaler** | StandardScaler |
| **Input Dimensions** | 2576 (46 × 56) |
| **Confidence Threshold** | 85% |

### 4. Data Management Layer

**Directory Structure:**

```
Face_Recognition_based_Access_Control/
├── face_lock_ui.py              # Main application
├── train_faces.py               # Training script
│
├── faces/                       # User face samples
│   ├── user1/
│   │   ├── user1_1.jpg
│   │   ├── user1_2.jpg
│   │   └── ...
│   └── user2/
│       ├── user2_1.jpg
│       └── ...
│
├── models/                      # Trained models
│   ├── face_classifier.pkl      # Logistic Regression model
│   ├── scaler.pkl              # Feature scaler
│   └── label_map.pkl           # User ID mapping
│
└── private_files/              # User vaults
    ├── user1/
    │   ├── document.pdf
    │   └── photo.jpg
    └── user2/
        └── secret.txt
```

## Data Flow Diagrams

### Registration Flow

```
┌─────────────┐
│   Start     │
└──────┬──────┘
       ↓
┌──────────────────────────┐
│ User enters username     │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Click "Add New User"     │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Open Camera              │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Capture 10 Face Images   │ ← Save to faces/username/
│ (Haar Cascade)           │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Extract Features         │ ← 2576-dim vectors
│ (Flatten 46×56 images)   │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Scale Features           │ ← StandardScaler
│ (Normalize)              │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Train Model              │ ← Logistic Regression
│ (80/20 split)            │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Save Models              │ ← pkl files
│ (classifier, scaler,     │
│  label_map)              │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Display Accuracy Metrics │ ← Classification report
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Success Message          │
└──────┬───────────────────┘
       ↓
┌─────────────┐
│    End      │
└─────────────┘
```

### Recognition Flow

```
┌─────────────┐
│   Start     │
└──────┬──────┘
       ↓
┌──────────────────────────┐
│ Click "Recognize Face"   │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Load Saved Models        │ ← pkl files
│ (classifier, scaler,     │
│  label_map)              │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Open Camera              │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Real-time Frame Capture  │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Haar Cascade Detection   │ ← Multiple faces possible
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ For Each Detected Face:  │
│ 1. Extract region        │
│ 2. Resize to 46×56       │
│ 3. Flatten (2576 feats)  │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Scale Features           │ ← Using saved scaler
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Predict Class & Confidence
│ Using saved classifier   │
└──────┬───────────────────┘
       ↓
┌──────────────────────────┐
│ Confidence > 85%?        │
└──────┬───────────────────┘
   YES│                │NO
      ↓                ↓
┌────────────────┐  ┌──────────────┐
│ Get Username   │  │ Continue     │
│ (label_map)    │  │ Recognition  │
└────┬───────────┘  └──────────────┘
     ↓
┌──────────────────────────┐
│ Close Camera             │
└──────┬───────────────────┘
     ↓
┌──────────────────────────┐
│ Open User Vault          │
└──────┬───────────────────┘
     ↓
┌─────────────┐
│    End      │
└─────────────┘
```

## File Formats

### Trained Model Files

**face_classifier.pkl**
- Format: scikit-learn joblib
- Type: LogisticRegression object
- Size: ~50-200 KB per user
- Contains: Weights for each user class

**scaler.pkl**
- Format: scikit-learn joblib
- Type: StandardScaler object
- Size: ~1-5 KB
- Contains: Mean and std dev for normalization

**label_map.pkl**
- Format: Python dictionary (joblib)
- Type: {int: str} mapping
- Size: <1 KB
- Contains: User ID → Username mapping

### Face Sample Files

**Format:** JPEG (.jpg)
**Dimensions:** 46×56 pixels (grayscale)
**Quality:** Generated from cv2.imwrite()
**Storage:** `faces/username/username_N.jpg`

## Performance Characteristics

### Time Complexity

| Operation | Time | Notes |
|-----------|------|-------|
| **Face Detection** | ~50ms | Per frame |
| **Feature Extraction** | ~5ms | Per face |
| **Prediction** | ~1ms | Per face |
| **Model Training** | 5-30s | Depends on user count |
| **File Upload** | <1s | For small files |

### Space Complexity

| Component | Space | Scaling |
|-----------|-------|---------|
| **Per User Samples** | ~300 KB | 10 images × 30KB |
| **Per Trained Model** | ~100 KB | Independent of users |
| **Scaler** | ~2 KB | Fixed |
| **Label Map** | <1 KB | ~10 bytes per user |

### System Requirements

| Resource | Minimum | Recommended |
|----------|---------|-------------|
| **RAM** | 4 GB | 8 GB+ |
| **CPU** | Dual-core | Quad-core+ |
| **Storage** | 500 MB | 1 GB+ |
| **Webcam** | 480p | 1080p+ |

## Security Architecture

### Current Security Features

1. **Per-User Isolation**
   - Separate face sample directories
   - Individual model predictions
   - Unique file vaults

2. **Confidence Thresholding**
   - 85% minimum confidence for access
   - Prevents false positive recognition
   - Model probability-based

3. **Local Storage**
   - Files stored locally on disk
   - No cloud transmission
   - OS filesystem permissions

### Potential Enhancements

1. **File Encryption**
   - Fernet encryption (AES 128)
   - PIN-based encryption key
   - Per-file encryption

2. **Liveness Detection**
   - Detect spoofing attempts
   - Real-time face movement tracking
   - Eye blink detection

3. **Multi-Face Recognition**
   - Support family/team scenarios
   - Permission-based access
   - Audit logging

## Error Handling

```
Application
├── Camera Errors
│   ├── Camera not found → Show error dialog
│   ├── Camera busy → Retry or exit
│   └── Frame read failure → Skip frame
│
├── ML Pipeline Errors
│   ├── Model not found → Train first
│   ├── Feature mismatch → Normalize or retrain
│   └── Prediction error → Reject access
│
├── File System Errors
│   ├── Directory not found → Create automatically
│   ├── File not found → Show warning
│   └── Permission error → Show error dialog
│
└── UI Errors
    ├── Invalid username → Show warning
    ├── Window close → Cleanup and exit
    └── User action → Graceful handling
```

## Extension Points

Developers can extend the system by:

1. **Custom Feature Extractors**
   - Replace pixel flattening with deep learning (CNN)
   - Add local feature descriptors (SIFT, SURF)

2. **Alternative Classifiers**
   - SVM for better accuracy
   - Random Forest for robustness
   - Neural Networks for complexity

3. **Additional Authentication**
   - PIN or password verification
   - Multi-factor authentication
   - Voice recognition

4. **Enhanced UI**
   - PyQt5/PySide for modern interface
   - Web frontend
   - Mobile app

5. **Cloud Integration**
   - Firebase backup
   - Distributed training
   - Remote vault access

---

**Last Updated**: January 2025
**Architecture Version**: 1.0
