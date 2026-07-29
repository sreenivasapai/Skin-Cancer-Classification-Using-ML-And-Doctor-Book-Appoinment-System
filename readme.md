# 🩺 Skin Cancer Classification and Doctor Appointment Booking System

## 📌 Project Overview

This project is an AI-powered healthcare web application that assists in the early detection of skin cancer using Deep Learning while providing an integrated doctor appointment booking system.

Users can upload an image of a skin lesion, receive an AI-generated prediction, view the associated risk level, and schedule an appointment with a dermatologist if required.

The application combines Artificial Intelligence, Medical Image Analysis, and Web Development to improve accessibility to preliminary skin cancer screening.

---

# 🎯 Objectives

- Detect skin cancer from dermoscopic images.
- Classify skin lesions using Deep Learning.
- Display prediction confidence and risk level.
- Allow users to book appointments with doctors.
- Store patient and appointment information securely.
- Provide a simple and user-friendly healthcare platform.

---

# ✨ Features

- Skin lesion image upload
- AI-based skin cancer classification
- Risk level prediction
- Doctor appointment booking
- Patient registration
- Appointment management
- Responsive web interface

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Backend Development |
| Flask | Web Framework |
| TensorFlow/Keras | Deep Learning |
| EfficientNetB3 | Image Classification Model |
| OpenCV | Image Processing |
| NumPy | Numerical Computing |
| Pandas | Data Processing |
| HTML5 | Frontend |
| CSS3 | Styling |
| JavaScript | User Interaction |
| MongoDB | Database |
| JSON | Configuration |

---

# 🧠 Machine Learning Model

Model Architecture:

- EfficientNetB3
- Transfer Learning
- Image Classification

Training Details

- Input Image Size: 300 × 300
- Optimizer: Adam
- Loss Function: Categorical Crossentropy
- Evaluation Metric: Accuracy
- Epochs: 50
- Framework: TensorFlow/Keras

---

# 📂 Dataset

The model was trained using publicly available dermoscopic skin lesion datasets containing multiple skin disease categories.

Dataset preprocessing included:

- Image resizing
- Normalization
- Data augmentation
- Train/Test split

---

# 🔄 System Workflow

1. User opens the web application.
2. Uploads a skin lesion image.
3. Image is preprocessed.
4. EfficientNetB3 extracts image features.
5. AI predicts the skin disease.
6. Risk level is displayed.
7. User can book an appointment with a doctor.
8. Appointment details are stored in the database.

---

# 📁 Project Structure

```
Skin-Cancer-Classification/
│
├── static/
├── templates/
├── app.py
├── risk_api.py
├── skinmate_rules_500.json
├── requirements.txt
├── README.md
└── test_openai.py
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Skin-Cancer-Classification.git
```

Move into the project

```bash
cd Skin-Cancer-Classification
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

# 📸 Screenshots

Include screenshots of:

- Home Page
- Image Upload Page
- Prediction Result
- Risk Analysis
- Doctor Appointment Page
- Appointment Confirmation

---

# 📊 Expected Output

- Skin disease prediction
- Prediction confidence
- Risk assessment
- Doctor recommendation
- Appointment booking confirmation

---

# 🔒 Security Features

- Input validation
- Secure file uploads
- Database protection
- Error handling

---

# 🚀 Future Enhancements

- Multiple disease classification
- Live doctor consultation
- Medical report generation
- Email notifications
- SMS appointment reminders
- Patient history management
- Multi-language support
- Cloud deployment
- Mobile application

---

# 📚 Skills Demonstrated

- Deep Learning
- Computer Vision
- Medical Image Classification
- Flask Development
- MongoDB
- AI Model Deployment
- Healthcare Application Development
- Image Processing
- Full Stack Development

---

# 👨‍💻 Author

**Sreenivasa Pai**

MCA Cybersecurity

Amrita Vishwa Vidyapeetham

GitHub: https://github.com/sreenivasapai

---

## ⭐ If you found this project useful, consider giving it a star!