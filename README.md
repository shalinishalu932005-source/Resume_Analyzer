# 🧠 AI Resume Analyzer

An intelligent Resume Analyzer that evaluates resumes based on job requirements using **Python, NLP, and Machine Learning**.

---

## 🚀 Features

- 📄 Resume Upload (PDF, DOCX, TXT)
- 🧠 NLP-based Text Processing
- 🎯 Skill Extraction
- 📊 Resume-Job Similarity Scoring
- 🤖 Role Prediction using ML
- 📈 Final Resume Score with Feedback

---

## 🛠 Tech Stack

- Python
- Streamlit
- Scikit-learn
- NLP (spaCy, NLTK)
- Machine Learning
- PDF & DOCX Parsing

---

## 📂 Project Structure

Resume_Analyzer/
│
├── app.py
├── config.py
├── resume_parser.py
├── text_processing.py
├── skill_extractor.py
├── similarity_score.py
├── role_prediction.py
├── scoring_system.py
│
├── utils/
│ ├── file_handler.py
│ └── helper_functions.py
│
├── models/
│ └── train_model.py
│
├── requirements.txt
└── README.md

## ⚙ Installation

1️⃣ Clone the repository

git clone <your-repo-link>


2️⃣ Create virtual environment

python -m venv venv


3️⃣ Activate virtual environment

venv\Scripts\activate


4️⃣ Install dependencies

pip install -r requirements.txt


---

## ▶ Run the Application

streamlit run app.py


---

## 🧠 How It Works

1. Resume text is extracted.
2. Text is cleaned using NLP techniques.
3. Skills are extracted and compared with job requirements.
4. Cosine similarity is calculated.
5. ML model predicts suitable job role.
6. Final weighted score is generated.

---

## 📌 Future Improvements

- Add Deep Learning model
- Add recruiter dashboard
- Add Resume improvement suggestions
- Add Database integration

---

## 👩‍💻 Developed By

Shalini.R 
BCA Student | AI & ML Enthusiast