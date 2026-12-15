
# ✂️ TailorMate – AI-Powered Body Measurement App

<h3 align="center">Your Perfect Fit, Powered by Artificial Intelligence.</h3>

<p align="center">
  An intelligent mobile application that automates human body measurements using Computer Vision, MediaPipe, and OpenCV.
</p>

<p align="center">
  <img src="https://drive.google.com/file/d/1zxQBDmoGjEWUgOs7a7eyE_U1hffvx1mR/view?usp=sharing" />
  <img src="https://drive.google.com/file/d/1_3ZAmfVOL4gb5Tn6S2RSuEeb86p2nYzj/view?usp=sharing" />
  <img src="https://drive.google.com/file/d/1KDnFZBbEbtyYUvfwhsCpSdizWE7pEpwv/view?usp=sharing" />
  <img src="https://drive.google.com/file/d/1OZKWhSHaJTmKEy00bU3DnF5YTvIBzEQi/view?usp=sharing" />
  <img src="https://img.shields.io/badge/MediaPipe-Pose_Detection-blue" />
  <img src="https://img.shields.io/badge/MongoDB-Database-green?logo=mongodb" />
</p>

---

## 📌 Table of Contents

- [🌟 About the Project](#-about-the-project)
- [🎯 Problem Statement](#-problem-statement)
- [✨ Key Features](#-key-features)
- [⚙️ How It Works](#️-how-it-works)
- [🏗️ System Architecture](#️-system-architecture)
- [🛠️ Technology Stack](#️-technology-stack)
- [📂 Project Structure](#-project-structure)
- [🚀 Getting Started](#-getting-started)
- [🔌 API Integration](#-api-integration)
- [📱 Application Screens](#-application-screens)
- [🔮 Future Enhancements](#-future-enhancements)
- [👨‍💻 Contributors](#-contributors)

---

## 🌟 About the Project

**TailorMate** is an AI-powered mobile application designed to simplify and automate human body measurements.

Traditional body measurement requires manual effort, measuring tapes, and professional assistance. TailorMate addresses this challenge by leveraging Computer Vision and pose estimation to identify human body landmarks and extract measurements from images.

The application combines a React Native mobile interface with a Python-based computer vision processing pipeline to provide a convenient and technology-driven measurement experience.

Our goal is to bridge the gap between Artificial Intelligence and the tailoring industry by making body measurement faster, more accessible, and more consistent.

## 🎯 Problem Statement

Traditional body measurement methods have several limitations:

- Time-consuming manual measurement procedures.
- Dependency on professional measurement assistance.
- Possibility of human errors and inconsistent measurements.
- Difficulty maintaining and accessing measurement records.
- Limited accessibility for remote tailoring and online clothing services.

**Our Solution:** TailorMate uses AI-driven pose estimation and image processing to automate body measurement, reducing manual intervention and improving measurement accessibility.

## ✨ Key Features

| Feature | Description |
|---|---|
| 📸 Image Capture | Capture or select user images through the mobile application. |
| 🧍 Pose Detection | Detect important human body landmarks using MediaPipe. |
| 📐 Body Measurement | Extract body-related measurements using computer vision techniques. |
| ✅ Image Validation | Validate input images before processing. |
| 🤖 AI Processing | Process images using Python, OpenCV, and pose estimation techniques. |
| 📊 Measurement Results | Present extracted measurements in an understandable format. |
| 🔐 User Authentication | Login and registration screens. |
| 💾 Data Management | Support persistent storage of user-related information and measurement records. |

## ⚙️ How It Works

TailorMate follows an image-to-measurement workflow:

1. **User Authentication:** Users register or log in to access the application.
2. **Image Input:** Users capture or upload the required body images.
3. **Image Validation:** The input is checked to ensure it is suitable for processing.
4. **Pose Estimation:** MediaPipe identifies important body landmarks.
5. **Image Processing:** OpenCV and Python processing techniques analyze the detected landmarks.
6. **Measurement Extraction:** The system calculates the required body measurements.
7. **Result Display:** Extracted measurements are returned to the application for presentation.

### 🔄 Processing Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Open TailorMate App]
    B --> C[Login / Register]
    C --> D[Capture or Upload Image]
    D --> E[Validate Image]
    E --> F{Image Valid?}
    F -- No --> G[Request Another Image]
    G --> D
    F -- Yes --> H[Python Processing Backend]
    H --> I[MediaPipe Pose Detection]
    I --> J[OpenCV Image Processing]
    J --> K[Body Measurement Extraction]
    K --> L[Return Measurement Results]
    L --> M[Display Results in Mobile App]
    M --> N([End])
```

## 🏗️ System Architecture

The project follows a mobile-client and computer-vision-backend architecture.

```mermaid
flowchart TB
    subgraph Mobile["📱 Mobile Application"]
        A[React Native + Expo]
        B[Login / Signup]
        C[Camera & Image Upload]
        D[Measurement Results]
    end

    subgraph Backend["⚙️ Python Processing Layer"]
        E[Image Validation]
        F[MediaPipe Pose Detection]
        G[OpenCV Processing]
        H[Measurement Extraction]
    end

    subgraph Database["💾 Data Layer"]
        I[(MongoDB)]
        J[User & Measurement Records]
    end

    A --> B
    A --> C
    C --> E
    E --> F
    F --> G
    G --> H
    H --> D
    A <--> I
    I --> J
```

## 🛠️ Technology Stack

### Frontend – Mobile Application

- **React Native:** Cross-platform mobile application development.
- **Expo:** Development and application execution environment.
- **React Navigation:** Screen navigation and routing.
- **JavaScript:** Application logic and component development.
- **Expo Camera / Image Picker:** Image capture and selection.

### Backend – Computer Vision

- **Python:** Backend processing and measurement calculations.
- **MediaPipe:** Human pose and landmark detection.
- **OpenCV:** Image processing and computer vision operations.
- **NumPy:** Numerical and mathematical computations.

### Database

- **MongoDB:** Storage of user information and measurement-related records.

## 📂 Project Structure

```text
TailorMate-main/
│
├── assets/                  # Images, icons and application assets
│
├── python/                  # Python computer vision backend
│   ├── Image validation
│   ├── Pose detection
│   └── Measurement extraction
│
├── screens/                 # React Native application screens
│   ├── HomeScreen
│   ├── LoginScreen
│   ├── SignupScreen
│   ├── MainScreen
│   ├── CameraScreen
│   ├── VideoPlayer
│   └── ResultScreen
│
├── App.js                   # Main application navigation
├── index.js                 # Application entry point
├── app.json                 # Expo configuration
├── package.json             # Dependencies and scripts
├── firebaseconfig.js        # Existing Firebase configuration
└── README.md
```

## 🚀 Getting Started

Follow these instructions to run the mobile application locally.

### Prerequisites

Make sure you have installed:

- Node.js (LTS)
- npm
- Python 3.x
- Git
- Expo Go or Android Studio Emulator

### 1. Clone the Repository

```bash
git clone https://github.com/KaeithEmmanuel/TailorMate-main.git
```

```bash
cd TailorMate-main
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Start the Expo Development Server

```bash
npx expo start
```

### 4. Run on Android

```bash
npx expo start --android
```

Alternatively, scan the QR code using Expo Go on your mobile device.

### 5. Run the Python Backend

Navigate to the Python backend directory:

```bash
cd python
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies if a requirements file is available:

```bash
pip install -r requirements.txt
```

Run the Python backend using its configured application entry point.

**Note:** Configure the backend API URL in the mobile application to connect the frontend and Python processing service. The exact backend startup command depends on the Python entry-point file.

## 🔌 API Integration

The computer vision backend exposes image-processing operations.

| Endpoint | Purpose |
|---|---|
| `/validate` | Validates the uploaded image before processing. |
| `/extract` | Extracts body measurements from the validated image. |

The mobile application communicates with the backend to submit images and retrieve processing results.

*Ensure that the API host, HTTP methods, request payloads, and response formats match the actual backend implementation.*

## 📱 Application Screens

The application includes the following screens:

- 🏠 Home Screen – Application introduction and navigation.
- 🔐 Login Screen – User authentication.
- 📝 Signup Screen – New user registration.
- 📊 Main Screen – Main application interface.
- 📷 Camera Screen – Image capture and upload.
- 🎥 Video Screen – Video playback interface.
- 📐 Result Screen – Display of extracted measurement results.

### Screenshots

<!-- Replace these placeholders with actual screenshots from your project. -->

| Home Screen | Login Screen |
|---|---|
| Add screenshot here | Add screenshot here |

| Camera Screen | Result Screen |
|---|---|
| Add screenshot here | Add screenshot here |

## 🔮 Future Enhancements

- Improve measurement accuracy across different body types and poses.
- Add real-time body landmark visualization.
- Support additional body measurements.
- Introduce measurement history and user profiles.
- Integrate personalized clothing recommendations.
- Enable integration with tailoring and e-commerce platforms.
- Improve image validation under different lighting and camera conditions.

## 🎓 Project Highlights

TailorMate demonstrates the practical application of Artificial Intelligence and Computer Vision in solving a real-world problem.

Key learning areas include:

- Cross-platform mobile application development.
- Human pose estimation and landmark detection.
- Image preprocessing and computer vision.
- Frontend and Python backend integration.
- API communication and database management.
- Applying machine learning concepts to real-world applications.

## 👨‍💻 Contributors

**Developed by: Kaeith Emmanuel Eddu**

- GitHub: [@KaeithEmmanuel](https://github.com/KaeithEmmanuel)

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub.

Your support and feedback are appreciated!

---

<p align="center">
  <b>TailorMate – Where Artificial Intelligence Meets Perfect Fit. ✂️</b>
</p>
