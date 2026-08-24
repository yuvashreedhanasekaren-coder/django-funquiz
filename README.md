# 🎮 FunQuiz — Django Quiz Game

> A simple interactive quiz game built with Django as part of my **Django Learning Project Series**.

FunQuiz is a category-based quiz application where users can select a quiz category, answer questions, track their score, and continue until the quiz is completed.

This project was developed as a practical way to learn and apply Django concepts through a small working application instead of studying each concept separately.

---

## 📌 Project Series

This project is part of my ongoing **Django Learning Project Series**, where I build small practical applications to understand different Django concepts through implementation.

**Project 2 — FunQuiz 🎮**

The series currently includes:

1. **Django To-Do Application** ✅
2. **Django FunQuiz** ✅

More Django projects will be added as I continue learning and applying different Django concepts.

---

## 🎯 Project Objective

The main objective of FunQuiz is to practice Django by building a complete quiz flow.

Through this project, I worked with:

* Django project and app structure
* Models and database integration
* Django ORM
* URL routing
* Views
* Templates
* Template inheritance
* Dynamic data rendering
* POST requests
* CSRF protection
* Conditional logic
* Session-based score tracking
* Dynamic question handling
* Responsive UI
* Git and GitHub project management

---

## ✨ Features

### 🎯 Category Selection

Users can select a quiz category before starting the game.

Example categories include:

* 🎬 Movies
* 🎵 Music

---

### ❓ Dynamic Questions

Questions are loaded dynamically from the database based on the selected category.

The quiz displays the current question number dynamically.

Example:

```text
Question 2 / 5
```

---

### 🏆 Dynamic Score Tracking

The player's score is updated while answering questions.

Example:

```text
Score: 1
```

The final score is displayed when the quiz ends.

---

### ✅ Answer Validation

The application checks the selected answer against the correct answer stored in the database.

Correct answers increase the score.

Wrong answers allow the quiz to continue without increasing the score.

---

### 🔄 Question Progression

After selecting an answer, the application moves to the next question.

The question count is updated dynamically throughout the quiz.

---

### 🚫 No Questions Handling

A separate `no_questions.html` page handles situations where a selected category does not contain available questions.

This prevents the application from failing when there is no quiz data available.

---

### 🎉 Game Over

After completing the available questions, the user is taken to the Game Over page.

The final score is displayed dynamically.

Example:

```text
Your Final Score: 4 / 5
```

---

### 🔁 Play Again

The Game Over page provides a **Play Again** option that takes the user back to the category selection flow.

---

### 🎨 Responsive UI

The interface was improved to provide a cleaner and more user-friendly experience on different screen sizes.

The application uses:

* Responsive layouts
* Flexible containers
* Hover effects
* Buttons
* Cards
* Mobile-friendly styling

---

## 🛠️ Technologies Used

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Programming language      |
| Django     | Web framework             |
| SQLite     | Database                  |
| HTML5      | Page structure            |
| CSS3       | Styling and responsive UI |
| Git        | Version control           |
| GitHub     | Source code hosting       |

---

## 🧠 Django Concepts Practiced

This project helped me practice the following Django concepts:

### 1. Django Project Structure

```text
quizgame/
├── settings.py
├── urls.py
├── asgi.py
└── wsgi.py
```

---

### 2. Django Application Structure

```text
quiz/
├── admin.py
├── apps.py
├── models.py
├── views.py
├── urls.py
├── tests.py
└── migrations/
```

---

### 3. Models

Quiz categories and questions are stored using Django models.

This allows the application to retrieve quiz data dynamically from the database.

---

### 4. Django ORM

The project uses Django ORM to retrieve categories and questions instead of writing raw SQL queries.

---

### 5. URL Routing

Different application pages are connected through Django URL patterns.

Examples include:

```text
/
categories/
quiz/<category_id>/
```

---

### 6. Views

The views handle:

* Category selection
* Question retrieval
* Answer submission
* Score calculation
* Question progression
* Game completion

---

### 7. Templates

Django templates are used to display dynamic data.

Examples:

```django
{{ question.question_text }}
{{ score }}
{{ count }}
{{ category.name }}
```

---

### 8. Template Inheritance

A common `base.html` template is used to maintain a consistent layout across pages.

Other templates extend it using:

```django
{% extends 'base.html' %}
```

---

### 9. Template Blocks

Reusable content areas are created using:

```django
{% block content %}
{% endblock %}
```

---

### 10. CSRF Protection

POST requests use Django's CSRF protection:

```django
{% csrf_token %}
```

---

### 11. Dynamic Data

The application dynamically displays:

* Category name
* Question number
* Question text
* Options
* Current score
* Final score

---

## 🔄 Application Flow

The complete application flow is:

```text
Home
  ↓
Select Category
  ↓
Load Questions
  ↓
Display Question
  ↓
Select Answer
  ↓
Check Answer
  ↓
Update Score
  ↓
Next Question
  ↓
More Questions?
  ├── Yes → Continue Quiz
  │
  └── No → Game Over
                ↓
            Final Score
                ↓
            Play Again
                ↓
           Category Selection
```

---

## 📂 Project Structure

```text
funquiz/
│
├── accounts/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
│
├── quiz/
│   ├── migrations/
│   ├── templates/
│   │   └── no_questions.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── quizgame/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/
│   ├── base.html
│   └── quiz/
│       ├── home.html
│       ├── categories.html
│       ├── quiz_page.html
│       └── game_over.html
│
├── screenshots/
│   ├── home.png
│   ├── categories.png
│   ├── quiz.png
│   └── answer-result.png
│
├── manage.py
├── .gitignore
└── README.md
```

---

## 📸 Screenshots

### 🏠 Home Page

The landing page introduces the FunQuiz application and provides an option to start the quiz.

![FunQuiz Home](screenshots/home.png)

---

### 🎯 Category Selection

Users can choose the category they want to play.

![Quiz Categories](screenshots/categories.png)

---

### ❓ Quiz Page

The quiz page displays:

* Current category
* Question number
* Current score
* Question
* Multiple-choice options

![Quiz Page](screenshots/quiz.png)

---

### 🏆 Quiz Result / Game Over

After completing the quiz, the final score is displayed and the user can play again.

![Quiz Result](screenshots/answer-result.png)

---

## 🧪 Testing

The application was manually tested through different game scenarios.

### Category Testing

* [x] Movies category
* [x] Music category

### Answer Testing

* [x] Correct answers
* [x] Wrong answers
* [x] Score updates

### Game Flow Testing

* [x] Question progression
* [x] Question count
* [x] Game Over
* [x] Final score
* [x] Play Again

### Edge Case Testing

* [x] Category with no questions
* [x] No-question page

### UI Testing

* [x] Home page
* [x] Category page
* [x] Quiz page
* [x] Game Over page
* [x] Mobile-friendly layout

---

## 🚫 Files Excluded from Git

The project uses `.gitignore` to prevent unnecessary or environment-specific files from being uploaded to GitHub.

Examples:

```text
venv/
__pycache__/
*.pyc
db.sqlite3
.env
.vscode/
.idea/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yuvashreedhanasekaren-coder/django-funquiz.git
```

### 2. Open the project

```bash
cd django-funquiz
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 5. Install Django

```bash
pip install django
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

### 8. Open the application

Visit:

```text
http://127.0.0.1:8000/
```

---

## 📚 Learning Outcomes

By completing this project, I gained practical experience with:

* Building Django applications from scratch
* Connecting Django models with SQLite
* Using Django ORM
* Creating dynamic views
* Handling GET and POST requests
* Passing data from views to templates
* Using template inheritance
* Working with Django URL patterns
* Managing quiz state and score
* Handling empty database results
* Designing a simple responsive interface
* Testing different application flows
* Managing a project using Git
* Publishing the project on GitHub

---

## 🚀 Future Improvements

Possible improvements for future versions include:

* User authentication
* User-specific scores
* Leaderboard
* Timer for each question
* More quiz categories
* Randomized questions
* Difficulty levels
* Question explanations
* High-score history
* Admin dashboard improvements
* Improved animations
* Database deployment
* Online hosting

---

## 📌 Project Status

**Completed ✅**

The current version successfully implements the core quiz functionality, category selection, dynamic questions, score tracking, game completion, and responsive UI.

---

## 👩‍💻 Learning Series

```text
Django Learning Project

        │
        ├── Project 1 → To-Do Application ✅
        │
        ├── Project 2 → FunQuiz 🎮 ✅
        │
        ├── Project 3 → Coming Next 🚧

```

This repository is part of my **Django Learning Project Series**, where I build practical mini-projects to learn and strengthen different Django concepts step by step.

## ⭐ Repository

If you find this project useful, feel free to explore the repository and follow the progress of the Django learning series.
