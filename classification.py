# ==============================================================
# STUDENT GRADE CLASSIFICATION - COMPLETE CASE STUDY
# Dataset: student_grade_classification_raw_50650.csv
# Steps 1 to 12: end-to-end ML classification in one Python file
# ==============================================================

import os
import warnings
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder, LabelEncoder
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report, confusion_matrix
)
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.neighbors import KNeighborsClassifier

# ---------------- STEP 1: UNDERSTAND DATASET ----------------
print("\n" + "="*70)
print("STEP 1: DATASET UNDERSTANDING")
print("="*70)
DATA_FILE = "student_grade_classification_raw_50650.csv"
TARGET = "Final_Grade"
print("Dataset: Student Grade Classification")
print("Goal: Predict student's final grade (A, B, C, D, F)")
print("Problem type: Multiclass classification")

# ---------------- STEP 2: LOAD DATA ----------------
print("\n" + "="*70)
print("STEP 2: LOAD DATASET")
print("="*70)
if not os.path.exists(DATA_FILE):
    raise FileNotFoundError(
        f"CSV not found: {DATA_FILE}\n"
        "Put this .py file and CSV file in the same folder."
    )
df = pd.read_csv(DATA_FILE)
print("Dataset loaded successfully!")
print("Rows and columns:", df.shape)
print(df.head())

# ---------------- STEP 3: BASIC UNDERSTANDING ----------------
print("\n" + "="*70)
print("STEP 3: BASIC DATA UNDERSTANDING")
print("="*70)
print("\nShape:", df.shape)
print("\nColumn names:\n", df.columns.tolist())
print("\nData types:")
df.info()
print("\nDescriptive statistics:\n", df.describe(include="all").transpose())
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nTarget values before cleaning:\n", df[TARGET].value_counts(dropna=False))

# ---------------- STEP 4: CLEANING / PREPROCESSING ----------------
print("\n" + "="*70)
print("STEP 4: DATA CLEANING / PREPROCESSING")
print("="*70)
df = df.drop_duplicates().copy()

# Normalize text fields and clean target labels
categorical_candidates = [
    "Gender", "Previous_Grade", "Internet_Access",
    "Parental_Support", "Extracurricular_Activities", TARGET
]
for col in categorical_candidates:
    if col in df.columns:
        df[col] = df[col].astype("string").str.strip()

df[TARGET] = df[TARGET].str.upper()
valid_grades = ["A", "B", "C", "D", "F"]
df[TARGET] = df[TARGET].replace(
    {"": pd.NA, "UNKNOWN": pd.NA, "ERROR": pd.NA, "?": pd.NA, "NAN": pd.NA}
)
df = df[df[TARGET].isin(valid_grades)].copy()

# Convert numerical columns; invalid text becomes NaN
numeric_columns = [
    "Age", "Study_Hours_Per_Week", "Attendance_Percentage",
    "Assignment_Score", "Midterm_Score", "Final_Exam_Score"
]
for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Range validation: values outside plausible ranges are treated as missing
if "Age" in df.columns:
    df.loc[(df["Age"] < 5) | (df["Age"] > 100), "Age"] = np.nan
if "Study_Hours_Per_Week" in df.columns:
    df.loc[(df["Study_Hours_Per_Week"] < 0) |
           (df["Study_Hours_Per_Week"] > 168), "Study_Hours_Per_Week"] = np.nan
for col in ["Attendance_Percentage", "Assignment_Score",
             "Midterm_Score", "Final_Exam_Score"]:
    if col in df.columns:
        df.loc[(df[col] < 0) | (df[col] > 100), col] = np.nan

# Clean categorical values and normalize inconsistent casing
for col in ["Gender", "Internet_Access", "Parental_Support",
            "Extracurricular_Activities", "Previous_Grade"]:
    if col in df.columns:
        df[col] = df[col].replace(
            {"": np.nan, "UNKNOWN": np.nan, "ERROR": np.nan, "?": np.nan}
        )
        df[col] = df[col].astype("object")
        df[col] = df[col].apply(
            lambda x: x.title() if isinstance(x, str) else x
        )

# Student ID is an identifier, not a useful predictive feature
if "Student_ID" in df.columns:
    df = df.drop(columns=["Student_ID"])

print("Cleaned dataset shape:", df.shape)
print("\nGrade counts after cleaning:\n", df[TARGET].value_counts())
print("\nMissing values after cleaning:\n", df.isnull().sum())

# ---------------- STEP 5: EXPLORATORY DATA ANALYSIS ----------------
print("\n" + "="*70)
print("STEP 5: EXPLORATORY DATA ANALYSIS (EDA)")
print("="*70)
os.makedirs("student_grade_outputs", exist_ok=True)

# Grade counts
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x=TARGET, order=valid_grades)
plt.title("Student Final Grade Distribution")
plt.xlabel("Final Grade")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("student_grade_outputs/grade_distribution.png", dpi=150)
plt.show()

# Numeric histograms
numeric_present = [c for c in numeric_columns if c in df.columns]
df[numeric_present].hist(figsize=(14, 10), bins=25)
plt.suptitle("Numeric Feature Distributions")
plt.tight_layout()
plt.savefig("student_grade_outputs/numeric_histograms.png", dpi=150)
plt.show()

# Correlation heatmap
plt.figure(figsize=(10, 7))
corr = df[numeric_present].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Numeric Features Correlation Heatmap")
plt.tight_layout()
plt.savefig("student_grade_outputs/correlation_heatmap.png", dpi=150)
plt.show()

# Boxplots by target, for each selected score feature
score_cols = [c for c in ["Assignment_Score", "Midterm_Score",
                          "Final_Exam_Score", "Attendance_Percentage"]
              if c in df.columns]
for col in score_cols:
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x=TARGET, y=col, order=valid_grades)
    plt.title(f"{col} by Final Grade")
    plt.tight_layout()
    plt.savefig(f"student_grade_outputs/{col}_by_grade.png", dpi=150)
    plt.show()

# ---------------- STEP 6: FEATURE SELECTION ----------------
print("\n" + "="*70)
print("STEP 6: FEATURE SELECTION")
print("="*70)
X = df.drop(columns=[TARGET])
y = df[TARGET]
print("Features (X):", X.columns.tolist())
print("Target (y):", TARGET)
print("Note: Final_Exam_Score may cause target leakage if grade is directly")
print("based on that exam score. Consider excluding it for a stricter study.")

# ---------------- STEP 7: TRAIN-TEST SPLIT ----------------
print("\n" + "="*70)
print("STEP 7: TRAIN-TEST SPLIT")
print("="*70)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# Preprocessing is fitted only on training data via pipelines
numeric_features = X_train.select_dtypes(include=["number"]).columns.tolist()
categorical_features = X_train.select_dtypes(exclude=["number"]).columns.tolist()

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore"))
])
preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_features),
    ("cat", categorical_pipeline, categorical_features)
])

# ---------------- STEP 8: BUILD CLASSIFICATION MODELS ----------------
print("\n" + "="*70)
print("STEP 8: CLASSIFICATION MODELS")
print("="*70)
models = {
    "Logistic Regression": LogisticRegression(max_iter=1500),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(
        n_estimators=150, random_state=42, n_jobs=-1
    ),
    "Extra Trees": ExtraTreesClassifier(
        n_estimators=150, random_state=42, n_jobs=-1
    ),
    "KNN": KNeighborsClassifier(n_neighbors=5)
}

# ---------------- STEP 9: EVALUATE MODELS ----------------
print("\n" + "="*70)
print("STEP 9: MODEL EVALUATION")
print("="*70)
results = []
fitted_models = {}

for name, classifier in models.items():
    print(f"\nTraining {name} ...")
    model_pipeline = Pipeline([
        ("preprocessing", preprocessor),
        ("classifier", classifier)
    ])
    model_pipeline.fit(X_train, y_train)
    predictions = model_pipeline.predict(X_test)
    fitted_models[name] = model_pipeline

    acc = accuracy_score(y_test, predictions)
    prec = precision_score(y_test, predictions, average="macro", zero_division=0)
    rec = recall_score(y_test, predictions, average="macro", zero_division=0)
    f1 = f1_score(y_test, predictions, average="macro", zero_division=0)

    results.append({
        "Model": name, "Accuracy": acc,
        "Macro_Precision": prec, "Macro_Recall": rec, "Macro_F1": f1
    })
    print(f"{name} Accuracy: {acc:.4f}")
    print(f"{name} Macro F1: {f1:.4f}")

# ---------------- STEP 10: COMPARE MODELS ----------------
print("\n" + "="*70)
print("STEP 10: MODEL COMPARISON")
print("="*70)
results_df = pd.DataFrame(results).sort_values(
    by="Macro_F1", ascending=False
).reset_index(drop=True)
print(results_df.to_string(index=False))
results_df.to_csv("student_grade_outputs/model_comparison.csv", index=False)

plt.figure(figsize=(10, 6))
sns.barplot(data=results_df, x="Model", y="Accuracy")
plt.title("Model Accuracy Comparison")
plt.ylabel("Accuracy")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig("student_grade_outputs/model_accuracy_comparison.png", dpi=150)
plt.show()

plt.figure(figsize=(10, 6))
sns.barplot(data=results_df, x="Model", y="Macro_F1")
plt.title("Model Macro-F1 Comparison")
plt.ylabel("Macro F1 Score")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig("student_grade_outputs/model_f1_comparison.png", dpi=150)
plt.show()

# ---------------- STEP 11: BEST MODEL + PREDICTION ----------------
print("\n" + "="*70)
print("STEP 11: BEST MODEL AND PREDICTION")
print("="*70)
best_model_name = results_df.loc[0, "Model"]
best_model = fitted_models[best_model_name]
print("Best model by Macro-F1:", best_model_name)
print("Best model metrics:\n", results_df.iloc[0].to_string())

best_predictions = best_model.predict(X_test)
print("\nClassification Report for Best Model:\n")
print(classification_report(y_test, best_predictions, labels=valid_grades,
                           zero_division=0))

cm = confusion_matrix(y_test, best_predictions, labels=valid_grades)
plt.figure(figsize=(7, 6))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=valid_grades, yticklabels=valid_grades)
plt.xlabel("Predicted Grade")
plt.ylabel("Actual Grade")
plt.title(f"Confusion Matrix - {best_model_name}")
plt.tight_layout()
plt.savefig("student_grade_outputs/best_model_confusion_matrix.png", dpi=150)
plt.show()

# Show one test record's actual and predicted grade
sample_index = X_test.index[0]
sample = X_test.loc[[sample_index]]
sample_actual = y_test.loc[sample_index]
sample_predicted = best_model.predict(sample)[0]
print("\nSample test student:")
print(sample.to_string(index=False))
print("Actual Grade:", sample_actual)
print("Predicted Grade:", sample_predicted)

# Predict grade for a new hypothetical student using dataset columns
new_student = {}
for col in X.columns:
    if col == "Age":
        new_student[col] = 18
    elif col == "Gender":
        new_student[col] = "Female"
    elif col == "Study_Hours_Per_Week":
        new_student[col] = 15
    elif col == "Attendance_Percentage":
        new_student[col] = 90
    elif col == "Assignment_Score":
        new_student[col] = 80
    elif col == "Midterm_Score":
        new_student[col] = 75
    elif col == "Final_Exam_Score":
        new_student[col] = 78
    elif col == "Previous_Grade":
        new_student[col] = "B"
    elif col == "Internet_Access":
        new_student[col] = "Yes"
    elif col == "Parental_Support":
        new_student[col] = "High"
    elif col == "Extracurricular_Activities":
        new_student[col] = "Yes"
    else:
        # Fallback for any additional column in this dataset
        new_student[col] = np.nan

new_student_df = pd.DataFrame([new_student], columns=X.columns)
new_grade = best_model.predict(new_student_df)[0]
print("\nNew hypothetical student input:")
print(new_student_df.to_string(index=False))
print("Predicted Final Grade:", new_grade)

# ---------------- STEP 12: FINAL CONCLUSION ----------------
print("\n" + "="*70)
print("STEP 12: FINAL CONCLUSION")
print("="*70)
best_row = results_df.iloc[0]
print(f"Models trained and evaluated: {len(models)}")
print(f"Best model (Macro-F1): {best_model_name}")
print(f"Accuracy: {best_row['Accuracy']:.4f}")
print(f"Macro Precision: {best_row['Macro_Precision']:.4f}")
print(f"Macro Recall: {best_row['Macro_Recall']:.4f}")
print(f"Macro F1: {best_row['Macro_F1']:.4f}")
print(f"Example new student predicted grade: {new_grade}")
print("\nConclusion: This case study cleaned and explored student data,")
print("trained five classification models, compared their performance,")
print("and used the best Macro-F1 model to predict a student's final grade.")
print("\nOutput files saved in folder: student_grade_outputs/")
print("Case study completed successfully!")
