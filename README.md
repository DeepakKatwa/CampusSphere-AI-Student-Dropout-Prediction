# 🎓 CampusSphere

## AI-Based Student Dropout Prediction & Counselling System

CampusSphere is an AI-powered full-stack web application designed to identify students at risk of dropping out and provide timely academic guidance, counselling and personalized interventions.

The system integrates Machine Learning, Explainable AI, Hybrid Risk Estimation and academic management into a centralized platform for educational institutions.

---

## 📌 Project Objectives

- Identify students at risk of dropping out.
- Provide early warnings and personalized academic guidance.
- Monitor student attendance and academic performance.
- Improve student engagement and study habits.
- Support faculty members and mentors in student monitoring.
- Enable data-driven institutional decision-making.
- Reduce dropout risk through timely interventions.

---

## 🚀 Key Features

### 👨‍🎓 Student Portal

- Personalized student dashboard
- AI-based dropout risk prediction
- Study Habit Mirror
- Anonymous Peer Nudge
- Micro Goal Engine
- What-If Simulator
- Academic performance monitoring
- Study hours and consistency tracking
- Goal progress monitoring
- Student profile management

### 👨‍🏫 Faculty Portal

- Faculty dashboard
- Assigned student management
- Section-wise student monitoring
- Class attendance management
- Class and laboratory information
- Timetable management
- Academic activity tracking

### 🤝 Mentor Portal

- Mentor dashboard
- Assigned student monitoring
- Student risk overview
- High-risk student identification
- Follow-up management
- Counselling and intervention tracking
- Mentor notes
- Parent alerts
- Notifications
- Mentoring reports

### 🛡️ Administrator Portal

- Centralized Command Center
- Student registration
- Faculty and mentor management
- Student assignment management
- Risk Intelligence
- Student risk distribution
- Priority student monitoring
- Faculty activity monitoring
- Mentor activity monitoring

---

## 🧠 Machine Learning Algorithms

The following supervised machine learning algorithms are used and compared:

1. Logistic Regression
2. Random Forest
3. XGBoost (Extreme Gradient Boosting)

XGBoost was selected as the best-performing model based on the reported evaluation results.

### Model Performance

| Evaluation Metric | XGBoost |
|-------------------|---------|
| Accuracy | 88.81% |
| Precision | 87.45% |
| Recall | 76.06% |
| F1-Score | 81.36% |
| ROC-AUC | 93.49% |

---

## 📊 Dataset

The project uses the Predict Students' Dropout and Academic Success dataset from the UCI Machine Learning Repository.

- Total student records: 4,424
- Input attributes: 36
- Training data: 80%
- Testing data: 20%
- Training records: 3,539
- Testing records: 885
- Learning type: Supervised Learning
- Classification type: Binary Classification

### Target Classes

- Dropout: 1
- Enrolled or Graduate: 0

Dataset Source:

https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success

---

## ⚡ Hybrid Risk Estimation

CampusSphere combines machine learning predictions with rule-based student context risk estimation.

Final Risk Score = (0.70 × ML Probability) + (0.30 × Context Risk Score)

The contextual risk assessment considers factors such as:

- Attendance percentage
- CGPA
- Academic backlogs
- Study hours
- Financial difficulties
- Assignment completion

### Risk Classification

| Risk Level | Risk Score |
|------------|------------|
| 🟢 Low Risk | Below 40% |
| 🟡 Medium Risk | 40% to below 70% |
| 🔴 High Risk | 70% and above |

Risk predictions are intended to support academic guidance and should not be used as the sole basis for decisions about students.

---

## 🔍 Explainable AI

The project uses SHAP (SHapley Additive exPlanations) to analyse the contribution of individual input attributes to machine learning predictions.

SHAP helps improve model interpretability and understand the factors influencing student dropout predictions.

---

## 🛠️ Technology Stack

### Frontend

- React.js
- JavaScript
- HTML5
- CSS3
- Node.js
- npm

### Backend

- Python
- FastAPI
- Uvicorn
- REST APIs
- Pydantic
- Python-jose

### Database

- MySQL
- SQLAlchemy ORM
- PyMySQL

### Artificial Intelligence & Machine Learning

- Scikit-learn
- XGBoost
- Random Forest
- Logistic Regression
- SHAP
- Pandas
- NumPy
- Joblib

### Development Tools

- Visual Studio Code
- Git
- GitHub

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Student] --> E[React.js Frontend]
    B[Faculty] --> E
    C[Mentor] --> E
    D[Administrator] --> E

    E <-->|REST API / JSON| F[FastAPI Backend]

    F --> G[Authentication and Role Management]
    F --> H[Machine Learning Prediction]
    F --> I[Academic and Attendance Management]
    F --> J[Mentoring and Intervention Management]

    H --> K[XGBoost Model]
    K --> L[Hybrid Risk Estimation]
    K --> M[SHAP Explainability]
    L --> N[Low / Medium / High Risk]

    F <-->|SQLAlchemy ORM| O[(MySQL Database)]
```

---

## 📂 Project Structure

```text
CampusSphere/
│
├── backend/
│   ├── ml/
│   ├── routes/
│   ├── services/
│   ├── app.py
│   ├── auth.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── requirements.txt
│
├── data/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── layouts/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── styles/
│   │   ├── utils/
│   │   ├── App.js
│   │   └── App.css
│   ├── package.json
│   └── package-lock.json
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure the following software is installed:

- Python 3
- Node.js and npm
- MySQL Server
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/DeepakKatwa/CampusSphere-AI-Student-Dropout-Prediction.git
```

Navigate to the project directory:

```bash
cd CampusSphere-AI-Student-Dropout-Prediction
```

### 2. Backend Setup

```powershell
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

### 3. Database Setup

Open MySQL Workbench or MySQL Command Line Client.

Create the project database:

```sql
CREATE DATABASE student_dropout;
```

Configure the database connection using your local MySQL credentials.

Keep database passwords and JWT secret keys in local environment variables rather than committing them to GitHub.

Initialize the required database tables according to the backend configuration.

### 4. Start the Backend Server

From the backend directory:

```bash
uvicorn app:app --reload
```

Default backend URL:

http://127.0.0.1:8000

FastAPI Swagger Documentation:

http://127.0.0.1:8000/docs

### 5. Frontend Setup

Open a new terminal in the project root directory.

```bash
cd frontend
npm install
npm start
```

Default frontend URL:

http://localhost:3000

---

## 🔄 Project Workflow

1. User selects the appropriate login portal.
2. The system authenticates the user.
3. The user accesses the role-based dashboard.
4. Student academic information is collected.
5. The machine learning model predicts dropout probability.
6. Hybrid risk estimation calculates the final risk score.
7. Students are classified into risk categories.
8. Faculty members monitor attendance and academic performance.
9. Mentors provide counselling, follow-ups and interventions.
10. Administrators monitor overall student risk and institutional activities.

---

## 📈 Project Results

The XGBoost model achieved a reported accuracy of 88.81% on the test dataset.

The application was functionally tested using:

- 45 sample students
- 3 faculty members
- 1 mentor

The observed student risk distribution was:

| Risk Category | Number of Students |
|---------------|--------------------|
| Low Risk | 32 |
| Medium Risk | 0 |
| High Risk | 13 |
| Total | 45 |

The results demonstrate the integration of machine learning prediction, academic monitoring and counselling workflows.

Further validation using real institutional data is required to establish the system's effectiveness in reducing actual student dropout rates.

---

## 📸 Application Screenshots

### Main Login Interface

<!-- Add main login screenshot here -->

### Student Dashboard

<!-- Add student dashboard screenshot here -->

### Faculty Dashboard

<!-- Add faculty dashboard screenshot here -->

### Mentor Dashboard

<!-- Add mentor dashboard screenshot here -->

### Administrator Command Center

<!-- Add administrator dashboard screenshot here -->

---

## 🌍 Sustainable Development Goal

This project aligns with:

SDG 4 – Quality Education

CampusSphere aims to support inclusive education, academic improvement, student retention and timely academic assistance through artificial intelligence.

---

## 🔮 Future Enhancements

- Mobile application development
- Cloud deployment
- Automated email and SMS alerts
- Advanced personalized academic recommendations
- Frontend visualization of SHAP explanations
- Real-time academic performance monitoring
- Integration with college management systems
- Multi-institution support
- Enhanced data security and privacy
- Validation using real institutional datasets

---

## 🎓 Academic Project

Project Title:
AI-Based Student Dropout Prediction & Counselling System

Application Name:
CampusSphere

Project Type:
Final Year Engineering Project

Domain:
Artificial Intelligence, Machine Learning and Full-Stack Web Development

Academic Year:
2026–2027

---

## 👨‍💻 Project Team

- Deepak Katwa
- Adarsh Pattar
- Praveen S
- Sanjay K R

### Project Guide

Mrs.Divyashree N

### Institution

East Point College Of Engineering & Technology

### Department

Computer Science And Engineering

---

## 🙏 Acknowledgements

- UCI Machine Learning Repository
- Scikit-learn
- XGBoost
- SHAP
- React.js
- FastAPI
- MySQL
- Project Guide and Department Faculty

---

## ⭐ Conclusion

CampusSphere combines artificial intelligence, academic monitoring, personalized student improvement tools and counselling into a single platform.

The project aims to help educational institutions identify at-risk students early, provide timely interventions and improve educational outcomes.

---

Developed as a Final Year Engineering Project.

CampusSphere — Predict Early. Guide Better. Empower Students.
