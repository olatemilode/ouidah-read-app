Ouidah App
A small librray app: members see books and loan an available one, and the librarian sees who has each book in the django admin
1. How to run 
###Backend (in WSL, inside the backend folder)

# cd backend
# python3 -m venv venv 
# source venv/bin/activate
# pip install django
# python manage.py makemigrations
# python manage.py migrate
# python manage.py createsuperuser
# python manage.py runserver
Add books and members at http://localhost:8000/admin/

### Frontend (in teh frontend folder) 

# npm install 
# npm run dev

### Test

# python manage.py test

2. Video

3. AI prompts
# Using the Ouidah app dcoument, create the Book, Member and Loan models fo Django
# In my Django project, write a borrow_book function view taht returns 400 if the book is a;ready on loan
# For the frontend, design a simple interactive page for user, shoing the available books and allow user login.

4. What AI got wrong that i changed 
# Some codes has missing colons and wrong indent and we still debug it together 
# added unnown path to url.py
