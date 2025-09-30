
Coffee Shop Django project (MySQL)

How to use:
1. Unzip the project folder to a location (example: D:\PythonClass\coffee_shop_mysql)
2. Create a Python virtual environment and activate it:
   python -m venv venv
   venv\Scripts\activate   (Windows)
3. Install dependencies:
   pip install -r requirements.txt
4. Create the MySQL database (run in MySQL shell or workbench):
   CREATE DATABASE coffee_shop_db CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
   (user: root, password: root assumed in settings.py)
5. Run migrations and create superuser:
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
6. Run server:
   python manage.py runserver
7. Open browser:
   http://127.0.0.1:8000/   -> Menu
   http://127.0.0.1:8000/admin/ -> Admin
