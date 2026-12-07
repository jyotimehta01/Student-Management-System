# 🎓 Student Management System – EduManage

EduManage is a web-based Student Management System developed using Python and Django. It helps manage students, teachers, courses, attendance, assignments, academic results and events through a simple and responsive interface.

## ✨ Features

- 📊 Dashboard with summary statistics
- 👨‍🎓 Student Management
- 👨‍🏫 Teacher Management
- 📚 Course Management
- 📅 Attendance Management
- 📝 Results Management
- 📋 Assignment Management
- 🗓️ Calendar and Event Management
- 📈 Reports and Statistics
- 🔍 Search and Pagination
- 🔐 Authentication
- 🌙 Light and Dark Mode
- 📱 Responsive Design
- 🔗 Django REST Framework Integration

## 🛠️ Technology Stack

- 🐍 Python
- 🌐 Django
- 🔗 Django REST Framework
- 🗄️ SQLite
- 🎨 HTML5, CSS3 and JavaScript
- 🅱️ Bootstrap 5
- ⚡ WhiteNoise

## 📁 Project Structure

```text
Student-Management-System/
├── assignments/
├── attendance/
├── calendar_app/
├── core/
├── courses/
├── reports/
├── results/
├── students/
├── teachers/
├── static/
│   └── css/
├── templates/
│   ├── assignments/
│   ├── calendar_app/
│   └── ...
├── build.sh
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

**1. Create a virtual environment**

```bash
python -m venv venv
```

**2. Activate the virtual environment**

```powershell
venv\Scripts\Activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Apply database migrations**

```bash
python manage.py migrate
```

**5. Create a superuser**

```bash
python manage.py createsuperuser
```

**6. Start the development server**

```bash
python manage.py runserver
```

🌐 **Application:** http://127.0.0.1:8000/

🔐 **Admin Panel:** http://127.0.0.1:8000/admin/

## 🧪 Run Tests

Run the following command to execute the automated tests:

```bash
python manage.py test
```

The project currently has 27 automated tests, all passing.

## 🚀 Deployment – Render

**Build Command:**

```bash
./build.sh
```

**Start Command:**

```bash
gunicorn core.wsgi:application
```

## 🗄️ Database

- SQLite is used as the project database.
- Production deployment requires persistent storage to preserve database records.

## 📌 Project Information

- **Project Name:** Student Management System – EduManage
- **Backend:** Python and Django
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript and Bootstrap

---

⭐ **EduManage – Simplifying Student Management**