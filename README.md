# 🎓 SnapClass – AI-Powered Smart Attendance Management System

<p align="center">
  <b>Making Attendance Faster, Smarter, and Easier Using AI</b>
</p>

<p align="center">
  An intelligent attendance management platform that uses Face Recognition and Voice Recognition to automate classroom attendance.
</p>

---

## 📌 About The Project

**SnapClass** is an AI-powered attendance management system designed to simplify and automate the traditional classroom attendance process.

Taking attendance manually in classrooms is time-consuming, inefficient, and prone to human errors. SnapClass solves this problem by integrating Artificial Intelligence, Computer Vision, and Voice Recognition to make attendance faster, smarter, and more reliable.

The platform provides separate portals for teachers and students. Teachers can create and manage subjects, capture classroom attendance using group photographs, use voice-based attendance, and maintain attendance records. Students can register using their face, log in through facial recognition, enroll in subjects, and track their attendance history.

The system uses facial embeddings and machine learning techniques to identify students, while voice embeddings provide an additional way to recognize students during attendance.

---

## ✨ Key Features

### 👨‍🏫 Teacher Portal

- **Teacher Registration:** Teachers can create an account using their name, username, and password.
- **Secure Login:** Registered teachers can log in using their credentials.
- **Subject Management:** Create and manage subjects with subject names, codes, and sections.
- **Student Enrollment Management:** Share unique subject codes with students to allow them to enroll.
- **AI Face Attendance:** Upload classroom photographs and automatically identify registered students.
- **Voice Attendance:** Take attendance using the voice recognition system.
- **Attendance Results:** View detected students, their attendance status, and the photographs in which they were detected.
- **Attendance Records:** Access historical attendance records for different subjects.
- **Attendance Statistics:** View the number of present students and total students for each attendance session.

### 👨‍🎓 Student Portal

- **Student Registration:** Create a student profile using a photograph captured through the camera.
- **Face Recognition Login:** Log in using facial recognition instead of traditional passwords.
- **Voice Enrollment:** Optionally register a voice sample for voice-based attendance.
- **Subject Enrollment:** Join subjects using unique subject codes.
- **Quick Enrollment:** Join a subject directly through a shared enrollment link.
- **Enrolled Subjects:** View all subjects in which the student is enrolled.
- **Attendance Tracking:** View total attendance sessions and attended sessions for each subject.
- **Unenrollment:** Leave a subject when required.

### 🤖 AI & Machine Learning Features

- Face detection using Dlib.
- Facial feature extraction and embedding generation.
- Student identification using facial embeddings.
- Support Vector Machine (SVM) classification using Scikit-learn.
- Voice embedding generation using Resemblyzer.
- Audio preprocessing using Librosa.
- Similarity-based voice identification.
- Automated attendance generation from detected student identities.

---

## 🛠️ Technology Stack

The project uses the following technologies:

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application and UI |
| NumPy | Numerical operations and embedding processing |
| Pandas | Attendance data processing and analysis |
| Dlib | Face detection and facial feature extraction |
| Scikit-learn | Machine learning and SVM classification |
| face_recognition_models | Pre-trained facial recognition models |
| Supabase | Database and backend services |
| Bcrypt | Password hashing support |
| Pillow (PIL) | Image processing |
| Segno | QR code generation support |
| Librosa | Audio processing |
| Resemblyzer | Voice embedding and speaker recognition |

---

## 🏗️ Project Architecture

SnapClass follows a modular architecture that separates the user interface, database operations, and AI processing pipelines.

```text
                    ┌─────────────────────┐
                    │      SnapClass      │
                    │   Streamlit App     │
                    └──────────┬──────────┘
                               │
                 ┌─────────────┴─────────────┐
                 │                           │
          ┌──────▼──────┐             ┌──────▼──────┐
          │ Student     │             │ Teacher     │
          │ Portal      │             │ Portal      │
          └──────┬──────┘             └──────┬──────┘
                 │                           │
                 └─────────────┬─────────────┘
                               │
                    ┌──────────▼──────────┐
                    │  Application Logic  │
                    └──────────┬──────────┘
                               │
             ┌─────────────────┼─────────────────┐
             │                 │                 │
      ┌──────▼──────┐   ┌──────▼──────┐   ┌──────▼──────┐
      │ Face        │   │ Voice       │   │ Database    │
      │ Pipeline    │   │ Pipeline    │   │ Layer       │
      └──────┬──────┘   └──────┬──────┘   └──────┬──────┘
             │                 │                 │
      ┌──────▼──────┐   ┌──────▼──────┐   ┌──────▼──────┐
      │ Dlib        │   │ Resemblyzer │   │  Supabase   │
      │ SVM         │   │ Librosa     │   │  Database   │
      └─────────────┘   └─────────────┘   └─────────────┘
```

---

## 📂 Project Structure

```text
snapclass-main/
│
├── app.py
│
├── requirements.txt
│
├── get-pip.py
│
├── .gitignore
│
└── src/
    │
    ├── screens/
    │   ├── home_screen.py
    │   ├── teacher_screen.py
    │   └── student_screen.py
    │
    ├── components/
    │   ├── header.py
    │   ├── footer.py
    │   ├── subject_card.py
    │   ├── dialog_auto_enroll.py
    │   ├── dialog_enroll.py
    │   ├── dialog_create_subject.py
    │   ├── dialog_share_subject.py
    │   ├── dialog_add_photos.py
    │   ├── dialog_attendance_result.py
    │   └── dialog_voice_attendance.py
    │
    ├── database/
    │   ├── config.py
    │   └── db.py
    │
    ├── pipelines/
    │   ├── face_pipeline.py
    │   └── voice_pipeline.py
    │
    └── ui/
        └── base_layout.py
```

**Main directories:**

- `screens/`: Contains the main application screens for students, teachers, and the home page.
- `components/`: Contains reusable UI components, dialogs, and subject management components.
- `database/`: Handles Supabase configuration and database operations.
- `pipelines/`: Contains the AI-based face and voice recognition pipelines.
- `ui/`: Contains application layout and styling functions.

---

## ⚙️ How The Project Works

### 1. Student Registration

1. A student opens the Student Portal.
2. The student captures a photograph using the camera.
3. The system detects the face in the photograph.
4. Facial embeddings are extracted using Dlib.
5. The student profile and facial embedding are saved in the database.
6. The machine learning classifier is refreshed.
7. The student can optionally record a voice sample for voice enrollment.

### 2. Student Login Using Face Recognition

1. The student opens the login section.
2. The camera captures a photograph.
3. The system extracts facial features.
4. The extracted embedding is compared with registered student embeddings.
5. If a matching student is identified, the student is logged in.

### 3. AI-Based Attendance Using Classroom Photos

1. The teacher logs in to the Teacher Portal.
2. The teacher selects the subject.
3. The teacher uploads one or more classroom photographs.
4. The face recognition pipeline detects faces in the images.
5. Facial embeddings are generated and compared against registered student data.
6. The system identifies recognized students.
7. Students are marked as Present or Absent based on the detection results.
8. The teacher can review the attendance results and save the attendance records.

### 4. Voice-Based Attendance

1. Students can optionally register their voice during profile creation.
2. The system generates voice embeddings using Resemblyzer.
3. During voice attendance, audio is processed using Librosa.
4. Voice segments are extracted and converted into embeddings.
5. The system compares voice embeddings against registered voice profiles.
6. Recognized students can be identified for attendance processing.

### 5. Subject Enrollment

1. Teachers create subjects.
2. Each subject has a unique subject code.
3. Teachers share the code with students.
4. Students enter the code to enroll.
5. Students can also join through a shared enrollment link.
6. Enrolled subjects become visible in the student dashboard.

### 6. Attendance Tracking

- Teachers can view attendance records for their subjects.
- Students can view their total attendance sessions.
- Students can track how many classes they attended.
- Attendance information is retrieved from the Supabase database.

---

## 🚀 Installation and Setup

Follow these steps to run SnapClass locally.

### Prerequisites

Make sure you have installed:

- Python 3.10 or a compatible Python version.
- Git.
- pip (Python package manager).
- A Supabase account.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Pratyushhirawat/snapclass-main.git
```

### Step 2: Navigate to the Project Directory

```bash
cd snapclass-main
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Supabase

SnapClass uses Supabase as its backend database.

1. Create a project on [Supabase](https://supabase.com/).
2. Open your Supabase project settings.
3. Obtain your Project URL and API key.
4. Create the required database tables according to the queries used in `src/database/db.py` and the application code.
5. Configure your Streamlit secrets.

Create a `.streamlit` directory in the project root:

```text
snapclass-main/
│
└── .streamlit/
    └── secrets.toml
```

Add the following configuration to `secrets.toml`:

```toml
SUPABASE_URL = "YOUR_SUPABASE_PROJECT_URL"
SUPABASE_KEY = "YOUR_SUPABASE_API_KEY"
```

**Important:** Never commit your actual Supabase credentials or secret keys to GitHub. Use a restricted key appropriate for your deployment and configure appropriate database access policies.

### Step 6: Run the Application

Execute the following command:

```bash
streamlit run app.py
```

The application will start locally. Open the URL displayed in your terminal, usually:

```text
http://localhost:8501
```

---

## 📦 Dependencies

The main dependencies are:

```text
streamlit
numpy
pandas
scikit-learn
dlib-bin
face_recognition_models
setuptools
supabase
bcrypt
segno
pillow
librosa
resemblyzer
```

All dependencies are listed in `requirements.txt`.

---

## 🧠 AI Models and Algorithms

### Face Recognition

SnapClass uses Dlib for face detection and facial feature extraction.

The face recognition pipeline performs the following operations:

- Detects faces in input images.
- Extracts facial landmarks.
- Generates 128-dimensional facial descriptors.
- Uses facial embeddings to identify registered students.
- Uses an SVM classifier for student identification when multiple student profiles are available.
- Applies a distance threshold to determine whether a detected face matches a registered student.

### Voice Recognition

The voice recognition pipeline uses Resemblyzer and Librosa.

It performs:

- Audio loading and preprocessing.
- Voice embedding generation.
- Speaker identification using embedding similarity.
- Bulk audio segmentation and speaker identification.

---

## 🔐 Security and Privacy

SnapClass processes biometric information, including facial and voice embeddings.

Important security considerations:

- Keep Supabase credentials private.
- Use secure password handling.
- Apply appropriate Supabase Row Level Security (RLS) policies.
- Restrict access to student and teacher records.
- Obtain informed consent before collecting biometric data.
- Provide appropriate data deletion and retention policies.
- Use HTTPS when deploying the application.

Biometric recognition is not guaranteed to be error-free. Attendance results should be reviewed by teachers before being finalized.

---

## 🔮 Future Improvements

Some possible enhancements for SnapClass include:

- Real-time classroom attendance using live video.
- Improved face recognition accuracy under different lighting conditions.
- Advanced voice recognition and noise filtering.
- Attendance reports with graphical analytics.
- Downloadable attendance reports in CSV and PDF formats.
- Email and notification integration.
- Admin dashboard for managing students and teachers.
- Mobile-friendly application experience.
- Advanced anti-spoofing and liveness detection.
- More detailed attendance analytics and insights.

---

## 🎯 Project Objectives

The primary objectives of SnapClass are:

1. To reduce the time required for manual classroom attendance.
2. To automate attendance using Artificial Intelligence.
3. To provide face-based student authentication.
4. To explore voice recognition as an alternative attendance method.
5. To simplify subject enrollment and management.
6. To provide teachers and students with accessible attendance records.
7. To create an efficient and scalable smart attendance platform.

---

## 👨‍💻 Developer

**Pratyush Hirawat**

GitHub: [@Pratyushhirawat](https://github.com/Pratyushhirawat)

Project Repository: [SnapClass](https://github.com/Pratyushhirawat/snapclass-main)

---

## ⭐ Support

If you find SnapClass interesting or useful, consider giving this repository a ⭐ on GitHub.

Contributions, suggestions, and feedback are always welcome!

---

<p align="center">
  <b>SnapClass – Making Attendance Smarter with AI 🚀</b>
</p>
