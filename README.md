 To-Do List

A clean, notebook-styled web application built with Django that helps you organize and keep track of all the tasks you need to complete each day. Add as many entries as you like, check them off once a task is done, and look back at your progress grouped by date—because few things compare to the satisfaction of ticking off a completed task on your list.

## Features

- **User Accounts & Profiles:** Register, log in, and customize your profile with a bio and clickable profile picture upload.
- **Daily Task Management:** Create, complete, and delete tasks in a warm, lined-notebook interface.
- **Date-Grouped History:** View all your tasks automatically organized by the date they were created.
- **Clean & Distraction-Free Design:** Warm paper aesthetics with clear typography and responsive layout.

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, Django Templates
- **Database:** SQLite (default for local development)



Follow these steps to run the project locally on your machine.

### 1. Clone the repository

git clone [https://github.com/](https://github.com/)<your-username>/<your-repo>.git
cd <your-repo>

### 2. Create and activate a virtual environment
Windows (PowerShell):


python -m venv venv
.\venv\Scripts\Activate.ps1



macOS / Linux:


python3 -m venv venv
source venv/bin/activate



### 3. Install dependencies

pip install -r requirements.txt


### 4. Apply database migrations

python manage.py migrate


### 5. Run the development server

python manage.py runserver


### Open your browser and go to http://127.0.0.1:8000/ to start using the app.

============================================================================================================================

---------------------------------------------------Project Structure--------------------------------------------------------

Plaintext
├── crud/                  # Main app (models, views, forms, URLs, templates)
│   └── templates/crud/    # HTML templates (base, home, history, profile, login, register)
├── demo_crud/             # Project settings and root URL configuration
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
