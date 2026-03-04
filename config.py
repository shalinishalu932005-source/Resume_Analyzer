import os

# ------------------------------
# 📁 Project Base Directory
# ------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "models")


# ------------------------------
# 📄 File Paths
# ------------------------------
SKILLS_FILE = os.path.join(DATA_DIR, "skills.csv")
TRAINING_DATA_FILE = os.path.join(DATA_DIR, "training_dataset.csv")

VECTORIZER_PATH = os.path.join(MODEL_DIR, "vectorizer.pkl")
ROLE_MODEL_PATH = os.path.join(MODEL_DIR, "role_classifier.pkl")


# ------------------------------
# ⚖️ Scoring Weights
# ------------------------------
SKILL_WEIGHT = 0.6
EXPERIENCE_WEIGHT = 0.2
EDUCATION_WEIGHT = 0.2


# ------------------------------
# 🎯 Similarity Threshold
# ------------------------------
HIGH_MATCH_THRESHOLD = 0.75
MEDIUM_MATCH_THRESHOLD = 0.50


# ------------------------------
# 🤖 ML Model Parameters
# ------------------------------
RANDOM_STATE = 42
MAX_FEATURES = 5000


# ------------------------------
# 📝 Allowed File Types
# ------------------------------
ALLOWED_EXTENSIONS = ["pdf", "docx"]
