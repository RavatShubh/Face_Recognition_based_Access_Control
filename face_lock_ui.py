import os
import cv2
import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk
import joblib
import numpy as np
from train_faces import train_model  # uses your updated file

# -----------------------------
# CONFIG
# -----------------------------
FACES_DIR = "faces"
MODELS_DIR = "models"
PRIVATE_DIR = "private_files"

os.makedirs(FACES_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(PRIVATE_DIR, exist_ok=True)

# -----------------------------
# UI SETUP
# -----------------------------
root = tk.Tk()
root.title("Face Recognition AppLock")
root.geometry("400x300")
root.resizable(False, False)

lbl_title = tk.Label(root, text="Face Recognition AppLock", font=("Arial", 16, "bold"))
lbl_title.pack(pady=20)


# -----------------------------
# CAPTURE USER IMAGES
# -----------------------------
def capture_user_images(username):
    user_dir = os.path.join(FACES_DIR, username)
    os.makedirs(user_dir, exist_ok=True)

    cap = cv2.VideoCapture(0)
    count = 0

    messagebox.showinfo("Info", "Press 'Q' to stop early if needed.")

    while True:
        ret, frame = cap.read()
        if not ret: 
            break

        cv2.imshow("Capturing Faces - Press Q to stop", frame)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        faces = face_detector.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            count += 1
            face = gray[y:y + h, x:x + w]
            cv2.imwrite(os.path.join(user_dir, f"{username}_{count}.jpg"), face)

            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.imshow("Capturing Faces - Press Q to stop", frame)

        if cv2.waitKey(1) & 0xFF == ord('q') or count >= 10:
            break

    cap.release()
    cv2.destroyAllWindows()
    messagebox.showinfo("Info", f"Captured {count} images for {username}.")


# -----------------------------
# ADD NEW USER
# -----------------------------
# it starts here
def add_new_user():
    username = username_entry.get().strip()
    if not username:
        messagebox.showwarning("Warning", "Please enter a username first.")
        return

    capture_user_images(username)
    # Train model after capturing
    train_model()
    messagebox.showinfo("Success", "Model trained successfully with updated accuracy. Check console for details.")


# -----------------------------
# RECOGNIZE FACE
# -----------------------------
def recognize_user():
    try:
        model = joblib.load(os.path.join(MODELS_DIR, "face_classifier.pkl"))
        scaler = joblib.load(os.path.join(MODELS_DIR, "scaler.pkl"))
        label_map = joblib.load(os.path.join(MODELS_DIR, "label_map.pkl"))
    except:
        messagebox.showerror("Error", "Model not found. Train first!")
        return

    cap = cv2.VideoCapture(0)
    face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    recognized_user = None

    messagebox.showinfo("Info", "Press 'Q' to quit recognition.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            # Extract face region
            face = gray[y:y + h, x:x + w] #cropping
            
            # Make sure same size as training
            # You must match these numbers with the ones used in train_faces.py
            face = cv2.resize(face, (46, 56))  # same dimensions as training

            # Flatten and reshape
            face_flattened = face.flatten().reshape(1, -1)

            # Scale features
            try:
                face_scaled = scaler.transform(face_flattened)
            except Exception as e:
                print(f"[ERROR] Feature mismatch: {e}")
                continue

            # Predict user and confidence
            prediction = model.predict(face_scaled)
            confidence = model.predict_proba(face_scaled).max() * 100

            if confidence > 85:
                recognized_user = label_map[int(prediction[0])]
                color = (0, 255, 0) # Green for recognized
                label = f"{recognized_user} ({confidence:.1f}%)"
            else:
                color = (0, 0, 255)
                label = "Unknown" # Red for unrecognized

            # Draw rectangle and text
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        cv2.imshow("Recognizing Face (Press Q to stop)", frame)

        # If recognized → open vault
        if recognized_user:
            messagebox.showinfo("Access Granted", f"Welcome, {recognized_user}!")
            cap.release()
            cv2.destroyAllWindows()
            open_vault(recognized_user)
            return

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    messagebox.showerror("Access Denied", "Face not recognized!")



# -----------------------------
# SECURE VAULT UI
# -----------------------------
# -----------------------------
# SECURE VAULT UI (UPDATED)
# -----------------------------
def open_vault(username):
    vault = tk.Toplevel(root)
    vault.title(f"{username}'s Secure Vault")
    vault.geometry("450x400")

    user_folder = os.path.join(PRIVATE_DIR, username)
    os.makedirs(user_folder, exist_ok=True)

    # --- File List Frame ---
    file_frame = tk.Frame(vault)
    file_frame.pack(pady=10, fill="both", expand=True)

    tk.Label(vault, text=f"Welcome, {username}", font=("Arial", 14, "bold")).pack(pady=5)

    # Listbox for showing files
    file_listbox = tk.Listbox(file_frame, width=50, height=10, selectmode=tk.SINGLE)
    file_listbox.pack(side=tk.LEFT, fill="both", expand=True)

    scrollbar = tk.Scrollbar(file_frame, orient="vertical", command=file_listbox.yview)
    scrollbar.pack(side=tk.RIGHT, fill="y")
    file_listbox.config(yscrollcommand=scrollbar.set)

    def refresh_file_list():
        """Refresh the file list display."""
        file_listbox.delete(0, tk.END)
        files = os.listdir(user_folder)
        if not files:
            file_listbox.insert(tk.END, "(No files uploaded yet)")
        else:
            for f in files:
                file_listbox.insert(tk.END, f)

    def upload_file():
        """Upload a file and refresh list."""
        file_path = filedialog.askopenfilename()
        if file_path:
            dest_path = os.path.join(user_folder, os.path.basename(file_path))
            with open(file_path, "rb") as src, open(dest_path, "wb") as dst:
                dst.write(src.read())
            messagebox.showinfo("Uploaded", f"File '{os.path.basename(file_path)}' stored securely!")
            refresh_file_list()

    def open_selected_file():
        """Open the selected file in system default app."""
        selected = file_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a file to open.")
            return
        filename = file_listbox.get(selected[0])
        if filename == "(No files uploaded yet)":
            return
        os.startfile(os.path.join(user_folder, filename))

    # Buttons for vault actions
    tk.Button(vault, text="Upload Private File", command=upload_file, width=25, bg="lightblue").pack(pady=5)
    tk.Button(vault, text="Open Selected File", command=open_selected_file, width=25, bg="lightgreen").pack(pady=5)
    tk.Button(vault, text="Refresh List", command=refresh_file_list, width=25, bg="lightgray").pack(pady=5)
    tk.Button(vault, text="Logout", command=vault.destroy, width=25, bg="lightcoral").pack(pady=20)

    refresh_file_list()



# -----------------------------
# MAIN UI ELEMENTS
# -----------------------------
tk.Label(root, text="Enter Username:").pack(pady=5)
username_entry = tk.Entry(root)
username_entry.pack(pady=5)

tk.Button(root, text="Add New User", command=add_new_user, width=20, bg="lightblue").pack(pady=5)
tk.Button(root, text="Recognize Face", command=recognize_user, width=20, bg="lightgreen").pack(pady=5)
tk.Button(root, text="Exit", command=root.destroy, width=20, bg="lightcoral").pack(pady=20)

root.mainloop()
