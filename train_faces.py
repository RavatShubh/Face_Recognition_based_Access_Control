# import os
# import cv2
# import numpy as np
# import joblib
# from sklearn.preprocessing import StandardScaler
# from utils import normalize_features

# # -----------------------------
# # CONFIG
# # -----------------------------
# DATASET_DIR = "dataset/orl_faces_jpg"
# MODEL_DIR = "models"
# EPOCHS = 1000
# LEARNING_RATE = 0.0001  # reduced for stability
# LAMBDA = 0.1  # L2 regularization

# os.makedirs(MODEL_DIR, exist_ok=True)

# # -----------------------------
# # LOAD DATA
# # -----------------------------
# X, y, label_map = [], [], {}
# label_counter = 0

# for person in os.listdir(DATASET_DIR):
#     person_path = os.path.join(DATASET_DIR, person)
#     if not os.path.isdir(person_path):
#         continue

#     label_map[label_counter] = person
#     for img_file in os.listdir(person_path):
#         if img_file.lower().endswith((".jpg", ".png", ".pgm")):
#             img_path = os.path.join(person_path, img_file)
#             try:
#                 # Load grayscale image and resize
#                 img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
#                 img = cv2.resize(img, (46, 56))  # smaller size -> 2576 features
#                 feature = img.flatten()
#                 X.append(feature)
#                 y.append(label_counter)
#             except Exception as e:
#                 print(f"[ERROR] Failed to process {img_path}: {e}")
#     label_counter += 1

# X = np.array(X)
# y = np.array(y)

# if len(X) == 0:
#     raise ValueError("❌ No valid images found in dataset!")

# print(f"[INFO] Total samples: {len(X)}, Features per sample: {X.shape[1]}")

# # -----------------------------
# # SCALE FEATURES
# # -----------------------------
# scaler = StandardScaler()
# X = scaler.fit_transform(X)

# # -----------------------------
# # ADD BIAS TERM
# # -----------------------------
# X = np.hstack([X, np.ones((X.shape[0], 1))])  # bias as last column

# # -----------------------------
# # INITIALIZE WEIGHTS
# # -----------------------------
# n_samples, n_features = X.shape
# weights = np.zeros(n_features)

# # -----------------------------
# # TRAINING LOOP (GRADIENT DESCENT)
# # -----------------------------
# for epoch in range(EPOCHS):
#     y_pred = X.dot(weights)
#     error = y_pred - y

#     # Gradient with L2 regularization (exclude bias)
#     grad = (1/n_samples) * (X.T.dot(error) + LAMBDA * np.append(weights[:-1], 0))
#     weights -= LEARNING_RATE * grad

#     if (epoch + 1) % 100 == 0:
#         mse = np.mean(error ** 2)
#         print(f"[Epoch {epoch+1}/{EPOCHS}] MSE: {mse:.6f}")

# # -----------------------------
# # SAVE MODEL
# # -----------------------------
# np.save(os.path.join(MODEL_DIR, "weights.npy"), weights)
# np.save(os.path.join(MODEL_DIR, "labels.npy"), y)
# joblib.dump(label_map, os.path.join(MODEL_DIR, "label_map.pkl"))
# joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))

# print("✅ Model trained and saved successfully!")




# import os
# import cv2
# import numpy as np
# import joblib
# from sklearn.preprocessing import StandardScaler
# from sklearn.linear_model import LogisticRegression
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score, classification_report
# from utils import normalize_features 

# # -----------------------------
# # CONFIG
# # -----------------------------
# DATASET_DIR = "dataset/orl_faces_jpg"
# MODEL_DIR = "models"
# TEST_SIZE = 0.2  # 80% training, 20% testing
# os.makedirs(MODEL_DIR, exist_ok=True)

# # -----------------------------
# # LOAD DATA
# # -----------------------------
# X, y, label_map = [], [], {}
# label_counter = 0

# for person in os.listdir(DATASET_DIR):
#     person_path = os.path.join(DATASET_DIR, person)
#     if not os.path.isdir(person_path):
#         continue

#     label_map[label_counter] = person
#     for img_file in os.listdir(person_path):
#         if img_file.lower().endswith((".jpg", ".png", ".pgm")):
#             img_path = os.path.join(person_path, img_file)
#             try:
#                 # Load grayscale image and resize
#                 img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
#                 img = cv2.resize(img, (46, 56))  # smaller size -> 2576 features
#                 feature = img.flatten()
#                 X.append(feature)
#                 y.append(label_counter)
#             except Exception as e:
#                 print(f"[ERROR] Failed to process {img_path}: {e}")
#     label_counter += 1

# X = np.array(X)
# y = np.array(y)

# if len(X) == 0:
#     raise ValueError("❌ No valid images found in dataset!")

# print(f"[INFO] Total samples: {len(X)}, Features per sample: {X.shape[1]}")

# # -----------------------------
# # SCALE FEATURES
# # -----------------------------
# scaler = StandardScaler()
# X = scaler.fit_transform(X)

# # -----------------------------
# # SPLIT DATA (Train/Test)
# # -----------------------------
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=TEST_SIZE, random_state=42, stratify=y
# )

# # -----------------------------
# # TRAIN LOGISTIC REGRESSION
# # -----------------------------
# print("[INFO] Training Logistic Regression model...")
# model = LogisticRegression(
#     max_iter=1000,
#     solver="lbfgs",
#     multi_class="multinomial",
#     C=1.0,             # smaller = stronger regularization
#     n_jobs=-1,
# )
# model.fit(X_train, y_train)

# # -----------------------------
# # EVALUATE MODEL
# # -----------------------------
# y_train_pred = model.predict(X_train)
# y_test_pred = model.predict(X_test)

# train_acc = accuracy_score(y_train, y_train_pred) * 100
# test_acc = accuracy_score(y_test, y_test_pred) * 100

# print(f"\n Training Accuracy: {train_acc:.2f}%")
# print(f"Testing Accuracy:  {test_acc:.2f}%\n")

# print("📊 Classification Report:")
# print(classification_report(y_test, y_test_pred))

# # -----------------------------
# # SAVE MODEL
# # -----------------------------
# joblib.dump(model, os.path.join(MODEL_DIR, "face_classifier.pkl"))
# joblib.dump(label_map, os.path.join(MODEL_DIR, "label_map.pkl"))
# joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))

# print("\n Model trained and saved successfully!")




import os
import cv2
import numpy as np
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# -----------------------------
# CONFIG
# -----------------------------
DATASET_DIR = "faces"
MODEL_DIR = "models"
TEST_SIZE = 0.2
os.makedirs(MODEL_DIR, exist_ok=True)

def train_model():
    X, y, label_map = [], [], {}
    label_counter = 0

    for person in os.listdir(DATASET_DIR):
        person_path = os.path.join(DATASET_DIR, person)
        if not os.path.isdir(person_path):
            continue

        label_map[label_counter] = person
        for img_file in os.listdir(person_path):
            if img_file.lower().endswith((".jpg", ".png", ".jpeg")):
                img_path = os.path.join(person_path, img_file)
                try:
                    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
                    img = cv2.resize(img, (46, 56))
                    X.append(img.flatten())
                    y.append(label_counter)
                except Exception as e:
                    print(f"[ERROR] Failed to load {img_path}: {e}")
        label_counter += 1

    X = np.array(X)
    y = np.array(y)

    if len(np.unique(y)) < 2:
        print("⚠️ Not enough users for training. Add at least two users.")
        return

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=TEST_SIZE, stratify=y, random_state=42
    )

    model = LogisticRegression(max_iter=1000, solver="lbfgs", multi_class="multinomial")
    model.fit(X_train, y_train)

    # -----------------------------
    # ACCURACY & REPORT
    # -----------------------------
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)

    train_acc = accuracy_score(y_train, y_train_pred) * 100
    test_acc = accuracy_score(y_test, y_test_pred) * 100

    print(f"\nTraining Accuracy: {train_acc:.2f}%")
    print(f"Testing Accuracy:  {test_acc:.2f}%")
    print("\n Classification Report:\n", classification_report(y_test, y_test_pred))

    # -----------------------------
    # SAVE MODEL
    # -----------------------------
    joblib.dump(model, os.path.join(MODEL_DIR, "face_classifier.pkl"))
    joblib.dump(label_map, os.path.join(MODEL_DIR, "label_map.pkl"))
    joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))

    print("\nModel trained and saved successfully!")
