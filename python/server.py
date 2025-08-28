from flask import Flask, jsonify, request
import cv2
import numpy as np
import mediapipe as mp
from body_matrix import load, measure, draw
from PIL import Image
import torch
import time
import math

app = Flask(__name__)

# Import the previously defined functions
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

# Load Pose model
pose = mp_pose.Pose()

KNOWN_DISTANCE = 1.5  # in meters
KNOWN_SHOULDER_WIDTH = 0.4  # in meters

def is_standing(landmarks, image_height):
    left_shoulder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER]
    right_shoulder = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER]
    left_hip = landmarks[mp_pose.PoseLandmark.LEFT_HIP]
    right_hip = landmarks[mp_pose.PoseLandmark.RIGHT_HIP]
    left_knee = landmarks[mp_pose.PoseLandmark.LEFT_KNEE]
    right_knee = landmarks[mp_pose.PoseLandmark.RIGHT_KNEE]
    left_foot = landmarks[mp_pose.PoseLandmark.LEFT_ANKLE]
    right_foot = landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE]

    def get_absolute_y(landmark):
        return int(landmark.y * image_height)
    
    y_shoulder = (get_absolute_y(left_shoulder) + get_absolute_y(right_shoulder)) / 2
    y_hip = (get_absolute_y(left_hip) + get_absolute_y(right_hip)) / 2
    y_knee = (get_absolute_y(left_knee) + get_absolute_y(right_knee)) / 2
    y_foot = (get_absolute_y(left_foot) + get_absolute_y(right_foot)) / 2

    return y_shoulder < y_hip < y_knee < y_foot

def estimate_distance(landmarks, frame_width):
    left_shoulder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER]
    right_shoulder = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER]

    x_left = int(left_shoulder.x * frame_width)
    x_right = int(right_shoulder.x * frame_width)

    pixel_shoulder_width = abs(x_right - x_left)

    if pixel_shoulder_width == 0:
        return None

    return (KNOWN_SHOULDER_WIDTH * frame_width) / (2 * pixel_shoulder_width)

def all_landmarks_detected(landmarks):
    required_landmarks = [
        mp.solutions.pose.PoseLandmark.NOSE,
        mp.solutions.pose.PoseLandmark.LEFT_EYE,
        mp.solutions.pose.PoseLandmark.RIGHT_EYE,
        mp.solutions.pose.PoseLandmark.LEFT_SHOULDER,
        mp.solutions.pose.PoseLandmark.RIGHT_SHOULDER,
        mp.solutions.pose.PoseLandmark.LEFT_ELBOW,
        mp.solutions.pose.PoseLandmark.RIGHT_ELBOW,
        mp.solutions.pose.PoseLandmark.LEFT_WRIST,
        mp.solutions.pose.PoseLandmark.RIGHT_WRIST,
        mp.solutions.pose.PoseLandmark.LEFT_HIP,
        mp.solutions.pose.PoseLandmark.RIGHT_HIP,
        mp.solutions.pose.PoseLandmark.LEFT_KNEE,
        mp.solutions.pose.PoseLandmark.RIGHT_KNEE,
        mp.solutions.pose.PoseLandmark.LEFT_ANKLE,
        mp.solutions.pose.PoseLandmark.RIGHT_ANKLE
    ]

    for landmark in required_landmarks:
        if landmarks[landmark].visibility < 0.5:
            return False
    return True

def validate(frame):
    frame_height, frame_width, _ = frame.shape

    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(image)
    dist = 0
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        distance = estimate_distance(results.pose_landmarks.landmark, frame_width)
        standing = is_standing(results.pose_landmarks.landmark, frame_height)
        detected = all_landmarks_detected(results.pose_landmarks.landmark)
        dist = distance

        return {
            "standing": standing,
            "distance_ok": distance,
            "all_landmarks_detected": detected
        }
    return {
        "standing": False,
        "distance_ok": dist,
        "all_landmarks_detected": False
    }

# Set up device (GPU if available)
device = "cuda" if torch.cuda.is_available() else "cpu"

def euclidean_distance(pt1, pt2):
    x1, y1 = pt1
    x2, y2 = pt2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

def get_circular(image_path):
    image_rgb = Image.open(image_path).convert("RGB")
    results = pose.process(image_rgb)
    if results.pose_landmarks:
        landmarks = results.pose_landmarks.landmark
        img_height, img_width, _ = image_rgb.shape

        def get_pixel_coords(landmark):
            """Convert relative coordinates to pixel values."""
            return int(landmark.x * img_width), int(landmark.y * img_height)

        # Chest Measurement (Shoulders)
        left_shoulder = get_pixel_coords(landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER])
        right_shoulder = get_pixel_coords(landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER])
        chest_width = np.linalg.norm(np.array(left_shoulder) - np.array(right_shoulder))
        chest_circumference = chest_width * 2.4  # Approximate conversion

        # Waist Measurement (Hips)
        left_hip = get_pixel_coords(landmarks[mp_pose.PoseLandmark.LEFT_HIP])
        right_hip = get_pixel_coords(landmarks[mp_pose.PoseLandmark.RIGHT_HIP])
        waist_width = np.linalg.norm(np.array(left_hip) - np.array(right_hip))
        waist_circumference = waist_width * 2.4  # Approximate conversion

        # Hip Measurement
        left_hip_bottom = get_pixel_coords(landmarks[mp_pose.PoseLandmark.LEFT_KNEE])
        right_hip_bottom = get_pixel_coords(landmarks[mp_pose.PoseLandmark.RIGHT_KNEE])
        hip_width = np.linalg.norm(np.array(left_hip_bottom) - np.array(right_hip_bottom))
        hip_circumference = hip_width * 2.5  # Approximate conversion
        result = {"chest": chest_circumference, "waist": waist_circumference, "hip": hip_circumference}
        return result
    return {"message": "No landmarks detected for circular measurements"}

def get_measurements(image_path):
    # Load models for keypoints detection and segmentation
    keypoints_model, keypoints_transform = load.keypoints_model(device)
    segment_model, segment_transform = load.segment_model(device)

    # Load and preprocess the image
    image = Image.open(image_path).convert("RGB")

    # Measure body dimensions
    results = measure.find_real_measures(
        image_frame=image,
        device=device,
        keypoints_model=keypoints_model,
        keypoints_transform=keypoints_transform,
        segment_model=segment_model,
        segment_transform=segment_transform
    )
    print(results)

    height, leg, hip, shoulder, markers, keypoints = results

    pixel_height = euclidean_distance(markers['top_head'], markers['left_ankle'])
    scale_factor = height/pixel_height

    # circular = get_measurements(image_path)

    # Store measurements in a dictionary
    measurements = {
        "height": height,
        "leg_length": leg,
        "hip_width": hip,
        "shoulder_width": shoulder,
        "hand_length": euclidean_distance(keypoints['left_shoulder'], keypoints['left_wrist'])*scale_factor,
        "half_hand_length": euclidean_distance(keypoints['left_shoulder'], keypoints['left_elbow'])*scale_factor,
        "torso_length": euclidean_distance(keypoints['left_shoulder'], keypoints['left_hip'])*scale_factor
    }

    # Print the measurements to console
    print("Body Measurements (in cm):")
    for key, value in measurements.items():
        print(f"{key}: {value:.2f} cm")

    # from PIL import ImageFont
    # # font_path = ImageFont.load_default()
    # font_path = "C:\\Users\\Gopi Harishitha\\Downloads\\Roboto-Bold.ttf"

    # # Visualize the measurements on the image
    # visualized_image = draw.visualize_measures(
    #     height, leg, hip, shoulder, markers, 
    #     image, font_path
    # )

    # # Save the processed image
    # # output_path = "processed_image.jpg"
    # # visualized_image.save(output_path)

    # # Show the processed image
    # visualized_image.show()
    return measurements


@app.route("/validate", methods=["POST"])
def validate_pose():
    if "image" not in request.files:
        return jsonify({"error": "No image provided"}), 400
    
    file = request.files["image"]
    image_np = np.frombuffer(file.read(), np.uint8)
    frame = cv2.imdecode(image_np, cv2.IMREAD_COLOR)

    # image_path = "pose.jpg"
    # frame = cv2.imread(image_path)
    if frame is None:
        return jsonify({"error": "Invalid image format"}), 400

    result = validate(frame)
    print(result)
    if result["all_landmarks_detected"] and result["distance_ok"]>=1.5 and result["standing"]:
        print("Image is valid")
    else:
        print("Image is Invalid")
    return jsonify(result)

@app.route("/extract", methods=["POST"])
def extract():
    if "image" not in request.files:
        return jsonify({"error": "No image Provided"}), 400
    file = request.files["image"]
    image_np = np.frombuffer(file.read(), np.uint8)
    frame = cv2.imdecode(image_np, cv2.IMREAD_COLOR)
    print("request", request.files)
    print("file",file)
    if frame is None:
        return jsonify({"error": "Invalid image format"}), 400
    result = get_measurements(file)
    # res = get_circular(file)
    # for k,v in res.items():
    #     result[k] = v
    return jsonify(result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)


# from flask import Flask, jsonify, request
# import os
# import cv2

# app = Flask(__name__)

# @app.route("/run-python", methods=["GET"])
# def run_python():
#     output = "Hello from Python API!"
#     return jsonify({"message": output})

# @app.route("/validate", methods=["POST"])
# def validate():
#     print("Hello world from validate")
#     # if "image" not in request.files:
#     #     return jsonify({"error": "No image part in the request"}), 400
#     # image = request.files["image"]
#     # if image.filename == "":
#     #     return jsonify({"error": "No selected file"}), 400
#     image_path = "pose.jpg"
#     photo = cv2.imread(image_path)
#     cv2.imshow("Image", photo)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
#     print(photo)
#     return jsonify({"message": "Hi"})

# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5000, debug=True)
