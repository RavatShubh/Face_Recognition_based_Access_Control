# User Guide - Face Recognition AppLock

## Table of Contents
1. [Getting Started](#getting-started)
2. [User Registration](#user-registration)
3. [Face Recognition](#face-recognition)
4. [File Vault Management](#file-vault-management)
5. [Tips & Best Practices](#tips--best-practices)
6. [Troubleshooting](#troubleshooting)

---

## Getting Started

### Launching the Application

```bash
python face_lock_ui.py
```

You should see the main window with:
- Title: "Face Recognition AppLock"
- Input field for username
- Three action buttons

---

## User Registration

### Step 1: Enter Username

1. Click on the text input field labeled "Enter Username:"
2. Type your desired username (e.g., `john_doe`, `alice123`)
3. Username must be alphanumeric and unique

### Step 2: Start Registration

Click the **"Add New User"** button

### Step 3: Face Capture Session

1. A message box will appear saying "Press 'Q' to stop early if needed"
2. A camera window will open with title "Capturing Faces - Press Q to stop"
3. Position your face in front of the camera
4. The system will automatically detect and capture your face
5. You'll see a green rectangle around your face during capture
6. 10 face images will be collected (approximately 2-3 seconds apart)

### Step 4: Monitor Capture Progress

Watch the console output for:
```
[INFO] Detected face at: (x, y, width, height)
[INFO] Captured image 1/10
[INFO] Captured image 2/10
...
```

### Step 5: Manual Stop

- Press 'Q' anytime to stop early
- Pressing 'Q' before 10 captures will still train with fewer samples

### Step 6: Model Training

Once capture is complete:
1. Console shows: "Model training started..."
2. Training metrics display:
   - Training Accuracy
   - Testing Accuracy
   - Classification Report

### Step 7: Success Confirmation

Message box displays:
```
"Captured X images for USERNAME.
Model trained successfully with updated accuracy."
```

Your user account is now registered!

---

## Face Recognition

### Starting Recognition

Click the **"Recognize Face"** button

### Recognition Process

1. A message appears: "Press 'Q' to quit recognition"
2. Camera window opens: "Recognizing Face (Press Q to stop)"
3. The system continuously analyzes your face in real-time
4. Green rectangles with confidence scores appear on detected faces

### Confidence Scoring

```
[Face Detected]
John (95.2%)  ← Confidence score
↑
≥ 85% → Access Granted
< 85% → Access Denied
```

### Access Granted

When confidence > 85%:
1. System recognizes you
2. Message: "Welcome, USERNAME!"
3. Camera closes automatically
4. **Secure Vault** opens with your files

### Access Denied

When confidence < 85%:
1. System shows: "Face not recognized!"
2. Camera closes
3. Access denied message
4. Return to main menu to try again

---

## File Vault Management

### Vault Window Features

After successful face recognition, your vault opens showing:

```
┌─────────────────────────────────┐
│  Welcome, USERNAME              │
├─────────────────────────────────┤
│ [File List]                     │
│ ├─ document.pdf                 │
│ ├─ photo.jpg                    │
│ └─ archive.zip                  │
└─────────────────────────────────┘
│ [Upload Private File] Button    │
│ [Open Selected File] Button     │
│ [Refresh List] Button           │
│ [Logout] Button                 │
```

### Uploading Files

1. Click **"Upload Private File"**
2. File dialog opens
3. Select any file from your computer
4. Click "Open" to upload
5. File is copied to `private_files/USERNAME/`
6. Success message: "File 'filename' stored securely!"
7. File list automatically refreshes

### Viewing Files

1. Select file from the list
2. Click **"Open Selected File"**
3. File opens in default system application
4. (PDF opens in PDF reader, images in image viewer, etc.)

### Refreshing File List

Click **"Refresh List"** to reload the file list without closing the vault

### Logging Out

Click **"Logout"** to:
1. Close the vault
2. Clear session
3. Return to main menu
4. Requires face recognition again to access vault

---

## Tips & Best Practices

### For Better Face Recognition

**Optimal Conditions:**
- ✅ Bright, even lighting (natural light or bright indoor lighting)
- ✅ Face fully visible (no obstruction)
- ✅ Face straight toward camera
- ✅ 30-60 cm distance from camera
- ✅ No glasses or minimal reflections
- ✅ Neutral or smiling expression

**Conditions to Avoid:**
- ❌ Backlighting or shadows on face
- ❌ Extreme angles (too much side profile)
- ❌ Too close (< 20 cm) or too far (> 100 cm)
- ❌ Wearing large sunglasses or face coverings
- ❌ Rapid head movements

### For Better Registration

1. **Variety**: Move slightly left/right during capture
2. **Natural Expression**: Use your normal facial expression
3. **Lighting**: Register in the same lighting you'll use for login
4. **Glasses**: If you wear glasses, register with them on
5. **Background**: Keep background simple and consistent

### File Management Tips

1. **Organization**: Use subdirectories or naming conventions
2. **File Types**: Any file type can be stored
3. **File Size**: No strict limit but larger files take longer
4. **Backup**: Important files are only on your computer
5. **Security**: Files are stored in `private_files/USERNAME/`

### Performance Tips

1. **System Resources**: Close unnecessary applications
2. **Camera Quality**: Higher resolution cameras improve accuracy
3. **Model Retraining**: More users = longer training time
4. **Storage**: Keep on SSD for faster access

---

## Troubleshooting

### Issue: Camera Won't Open

**Symptoms:**
- "No camera found" error
- Black camera window

**Solutions:**
1. Check if another app is using camera (Zoom, Skype, etc.)
2. Restart the application
3. Update camera drivers
4. Try different USB port
5. Restart computer

### Issue: Face Not Detected During Registration

**Symptoms:**
- "Captured 0 images" message
- No green rectangles

**Solutions:**
1. Improve lighting conditions
2. Move closer to camera (30-50 cm)
3. Face the camera directly
4. Remove objects blocking face (hands, hats)
5. Try different camera position
6. Check camera is not dirty

### Issue: Face Recognized as Wrong Person

**Symptoms:**
- System says "Welcome, John!" but you're not John

**Solutions:**
1. Register again with better lighting/angles
2. Add more face samples
3. Ensure sufficient distance between users
4. Check system background conditions

### Issue: Accuracy Too Low (Many "Unknown" messages)

**Symptoms:**
- Repeatedly getting access denied

**Solutions:**
1. Re-register with better conditions
2. Move to better lighting
3. Face camera more directly
4. Stay consistent distance (30-60 cm)
5. Remove reflective objects

### Issue: Model Training Takes Too Long

**Symptoms:**
- Training stuck for 5+ minutes

**Solutions:**
1. Close other applications
2. Check system RAM (should have 4GB+)
3. Check CPU usage
4. Restart computer
5. Reduce number of users

### Issue: "File not found" Error

**Symptoms:**
- File list shows empty
- Error when trying to open file

**Solutions:**
1. Click "Refresh List"
2. Check `private_files/USERNAME/` folder exists
3. Ensure file wasn't deleted externally
4. Logout and login again

---

## FAQ

**Q: Can I add multiple users?**
A: Yes! Repeat registration for each user. Each user gets separate authentication.

**Q: Is my data encrypted?**
A: Files are stored locally in `private_files/USERNAME/`. Use OS-level encryption for additional security.

**Q: Can I run this on Linux/Mac?**
A: Yes! The application is cross-platform. Use Python 3.8+.

**Q: How many users can the system support?**
A: Theoretically unlimited, but more users = longer training time.

**Q: What if I forget my username?**
A: Check the `faces/` directory for your username folders.

**Q: Can I delete a user?**
A: Manually delete the `faces/USERNAME/` and `private_files/USERNAME/` folders, then retrain the model.

**Q: How accurate is face recognition?**
A: ~85%+ accuracy with good lighting and camera. Accuracy improves with more users registered properly.

---

## Support

For more help:
- Check the README.md file
- Review INSTALLATION.md for setup issues
- Open an issue on [GitHub Issues](https://github.com/RavatShubh/Face_Recognition_based_Access_Control/issues)
