# cerebro_2026
# 🎓 Academic Procrastination Detection Using Machine Learning

## 📌 Project Overview

Academic Procrastination Detection is a Machine Learning-based project designed to identify and analyze student procrastination patterns using academic activity and assessment submission data.

The project uses the **Open University Learning Analytics Dataset (OULAD)** to analyze students' online learning activities, submission timings, and behavioral patterns.

It aims to identify students who frequently postpone their academic work and provide evidence-based explanations of their procrastination behavior.

## 🎯 Objectives

- Analyze student online learning activities.
- Identify last-minute assignment submission behavior.
- Detect repeated postponement patterns.
- Analyze changes in submission timing.
- Identify activity patterns around assessment deadlines.
- Generate explainable student-level procrastination reports.

## ✨ Key Features

1. **Last-Minute Activity Detection** – Identifies assessments submitted within two days of the deadline or after the deadline.

2. **Repeated Postponement Detection** – Detects repeated near-deadline submission behavior across consecutive assessments.

3. **Increasing Delay Detection** – Analyzes whether submission timing progressively moves closer to deadlines.

4. **Deadline Clustering** – Identifies students whose submissions are frequently concentrated near assessment deadlines.

5. **Long Inactivity to Sudden Activity** – Detects long gaps followed by sudden near-deadline activity.

6. **Student Activity Analysis** – Analyzes clicks, active days, learning resources, and online activity.

7. **Explainable Reports** – Generates student-level reports with detected patterns and supporting evidence.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Random Forest Classifier
- Joblib
- Jupyter Notebook / Kaggle Notebook

## 📊 Dataset

**Dataset:** Open University Learning Analytics Dataset (OULAD)

The project uses the following dataset files:

- `studentInfo.csv`
- `studentAssessment.csv`
- `studentRegistration.csv`
- `studentVle.csv`
- `vle.csv`
- `assessments.csv`
- `courses.csv`

These files contain information about student demographics, assessments, submissions, registrations, and online learning activities.

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Classifier

The model uses academic activity features such as:

- Total Clicks
- Active Days
- Activity Records
- Unique Learning Resources
- Average Clicks per Activity
- Maximum Clicks in a Single Activity
- Total Submissions

A student-wise train-test split using `GroupShuffleSplit` is also implemented to evaluate performance on students not included in the training set.

## 📈 Model Performance

**Student-wise Validation Results**

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 84.18% |
| Precision | 93.63% |
| Recall | 88.74% |
| F1-Score | 91.12% |

*These results correspond to the student-wise Random Forest validation experiment.*

## 📑 Explainable Student Reports

The project generates reports containing:

- Student ID
- Total assessments analyzed
- Detected procrastination patterns
- Last-minute submission percentage
- Repeated postponement evidence
- Learning activity statistics
- Overall behavioral assessment

The explanations are based on observed academic activity and submission history.

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project directory**

```bash
cd Academic-Procrastination-Detection
```

**3. Install the required libraries**

```bash
pip install pandas numpy matplotlib seaborn scikit-learn joblib
```

**4. Open the Jupyter Notebook**

```bash
jupyter notebook
```

**5. Load the OULAD dataset**

Download the dataset and update the dataset path in the notebook.

**6. Run the notebook cells**

Execute the notebook cells step by step to perform data preprocessing, feature engineering, model training, evaluation, and student-level report generation.

## 🔮 Future Scope

- Develop a web-based student monitoring dashboard.
- Integrate real-time learning activity analysis.
- Provide personalized study recommendations.
- Generate automated academic performance insights.
- Improve early identification of procrastination patterns.

## 👩‍💻 Developed By

**Pallavi Shree**

BCA Final Year  
Bhawanipur Global Campus, Kolkata

---

⭐ If you find this project interesting, consider giving this repository a star
