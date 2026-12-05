# Student Management System – EduManage



A web-based Student Management System developed using Python and Django.



## Features


- Dashboard with summary statistics

- Student Management

- Teacher Management

- Course Management

- Attendance Management

- Results Management

- Reports and Statistics

- Search and Pagination

- Authentication

- Light and Dark Mode

- Responsive Design

- REST Framework Integration



## Technology Stack



- Python

- Django

- Django REST Framework

- SQLite

- HTML5, CSS3, JavaScript

- Bootstrap 5

- WhiteNoise



## Project Structure



```text

Student-Management-System/

├── attendance/

├── core/

├── courses/

├── reports/

├── results/

├── students/

├── teachers/

├── static/

├── templates/

├── build.sh

├── manage.py

├── requirements.txt

└── README.md

```



## Installation & Setup



```bash

python -m venv venv

```



```powershell

venv\Scripts\Activate

```



```bash

pip install -r requirements.txt

```



```bash

python manage.py migrate

```



```bash

python manage.py createsuperuser

```



```bash

python manage.py runserver

```



**Application:** http://127.0.0.1:8000/



**Admin Panel:** http://127.0.0.1:8000/admin/



## Run Tests



```bash

python manage.py test

```



## Deployment – Render



**Build Command:**



```bash

./build.sh

```



**Start Command:**



```bash

gunicorn core.wsgi:application

```



## Database



SQLite



For production, persistent storage is required to preserve database records.



## Project



**Name:** Student Management System – EduManage



**Backend:** Python & Django



