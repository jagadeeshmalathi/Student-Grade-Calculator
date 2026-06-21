# 🎓 Streamlit Student Grade Calculator

A simple beginner-friendly web application built with **Python** and **Streamlit**.  
The app accepts a student mark between **0 and 100** and displays the corresponding letter grade.

## 🚀 Features

- Enter a mark between 0 and 100
- Calculate grades from A to E
- Friendly validation messages
- Clear display of the entered mark and grade
- Simple and responsive Streamlit interface

## 📊 Grading Scale

| Mark Range | Grade |
|------------|-------|
| 90 – 100   | A     |
| 80 – 89    | B     |
| 70 – 79    | C     |
| 60 – 69    | D     |
| Below 60   | E     |

## 🛠️ Technologies Used

- Python
- Streamlit

## 📁 Project Structure

```text
grade-app/
│
├── grade_app.py
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd grade-app
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

#### Windows PowerShell

```powershell
venv\Scripts\Activate.ps1
```

#### Windows Command Prompt

```cmd
venv\Scripts\activate.bat
```

#### macOS/Linux

```bash
source venv/bin/activate
```

### 4. Install Streamlit

```bash
pip install streamlit
```

## ▶️ Run the Application

```bash
streamlit run grade_app.py
```

The app will open in your browser at:

```text
http://localhost:8501
```

## 🧪 Sample Test Cases

| Entered Mark | Expected Grade |
|--------------|----------------|
| 95           | A              |
| 85           | B              |
| 75           | C              |
| 65           | D              |
| 45           | E              |

## ✅ Invalid Input Handling

The input field only accepts marks from 0 to 100.  
If the user does not enter a mark before clicking the calculate button, the app displays a friendly warning instead of crashing.

## 📌 Assignment Summary

This project was created as part of the **Gen AI Architect Program – Streamlit Student Grade App Assignment**.

## 🔮 Future Improvements

- Add multiple subjects
- Calculate total and average marks
- Display pass or fail status
- Add student name input
- Improve the interface with custom styling

## 👤 Author

**Jagadeesh**
