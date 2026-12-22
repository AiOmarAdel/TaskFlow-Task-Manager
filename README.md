# TaskFlow – Task Management System

A simple and user-friendly Task Management Web Application built with **Python Flask, HTML, CSS, and SQLite**.

TaskFlow helps users organize their daily tasks, track progress, and manage priorities through a clean dashboard.

## Features

- Add new tasks.
- View all tasks.
- Set task priorities (Low, Medium, High).
- Add task descriptions and due dates.
- Mark tasks as completed.
- Delete tasks.
- Track total, completed, and pending tasks.
- Store tasks using SQLite.

## Technologies Used

- **Python**
- **Flask**
- **SQLite**
- **HTML5**
- **CSS3**
- **Jinja2**

## Project Structure

```text
TaskManager/
│
├── app.py
├── tasks.db
├── templates/
│   └── index.html
├── static/
│   └── css/
│       └── style.css
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/TaskManager.git
```

### 2. Navigate to the project directory

```bash
cd TaskManager
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install Flask
```

### 6. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Future Improvements

- User Registration and Login.
- User-specific task management.
- Search and filter tasks.
- Edit existing tasks.
- Deploy the application online.

## Author

**Omar Adel**

AI Student | MLops |LLMops |Ai Engineer

---

*This project was built as a practical application of Python Flask, HTML, CSS, and SQLite fundamentals.*
