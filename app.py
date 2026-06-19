from flask import Flask, render_template, request, redirect, session
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.secret_key = "library_secret_key"

BOOKS_FILE = "books.txt"
USERS_FILE = "users.txt"
ISSUED_FILE = "issued_books.txt"


# ==========================
# CREATE FILES
# ==========================
def create_files():
    for file in [BOOKS_FILE, USERS_FILE, ISSUED_FILE]:
        if not os.path.exists(file):
            open(file, "w").close()

create_files()


# ==========================
# HOME
# ==========================
@app.route('/')
def index():
    return render_template('index.html')


# ==========================
# LOGIN PAGE
# ==========================
@app.route('/login_page')
def login_page():
    return render_template('login.html')


# ==========================
# REGISTER PAGE
# ==========================
@app.route('/register')
def register():
    return render_template('register.html')


# ==========================
# REGISTER USER
# ==========================
@app.route('/register_user', methods=['POST'])
def register_user():

    name = request.form['name']
    student_id = request.form['student_id']
    course = request.form['course']
    phone = request.form['phone']
    password = request.form['password']

    with open(USERS_FILE, "a") as f:
        f.write(
            f"{name},{student_id},{course},{phone},{password}\n"
        )

    return redirect('/login_page')


# ==========================
# LOGIN
# ==========================
@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']
    role = request.form['role']

    # ADMIN LOGIN
    if role == "admin":

        if username == "admin" and password == "admin123":

            session['user'] = "Admin"
            session['role'] = "admin"

            return redirect('/admin')

        return "Invalid Admin Login"

    # STUDENT LOGIN
    with open(USERS_FILE, "r") as f:

        for line in f:

            data = line.strip().split(",")

            if len(data) == 5:

                name = data[0]
                student_id = data[1]
                user_password = data[4]

                if (
                    student_id == username
                    and user_password == password
                ):

                    session['user'] = name
                    session['student_id'] = student_id
                    session['role'] = "student"

                    return redirect('/student')

    return "Invalid Student Login"


# ==========================
# ADMIN DASHBOARD
# ==========================
@app.route('/admin')
def admin():

    if session.get('role') != 'admin':
        return redirect('/login_page')

    books = []

    with open(BOOKS_FILE, "r") as f:

        for line in f:

            data = line.strip().split(",")

            if len(data) == 3:

                books.append({
                    "name": data[0],
                    "author": data[1],
                    "copies": data[2]
                })

    return render_template(
        'admin.html',
        books=books
    )


# ==========================
# ADD BOOK
# ==========================
@app.route('/add_book', methods=['POST'])
def add_book():

    if session.get('role') != 'admin':
        return redirect('/login_page')

    book_name = request.form['book_name']
    author_name = request.form['author_name']
    copies = request.form['copies']

    with open(BOOKS_FILE, "a") as f:

        f.write(
            f"{book_name},{author_name},{copies}\n"
        )

    return redirect('/admin')


# ==========================
# STUDENT DASHBOARD
# ==========================
@app.route('/student')
def student():

    if session.get('role') != 'student':
        return redirect('/login_page')

    books = []

    with open(BOOKS_FILE, "r") as f:

        for line in f:

            data = line.strip().split(",")

            if len(data) == 3:

                books.append({
                    "name": data[0],
                    "author": data[1],
                    "copies": data[2]
                })

    return render_template(
        'student.html',
        books=books,
        name=session['user']
    )


# ==========================
# ISSUE BOOK
# ==========================
@app.route('/issue', methods=['POST'])
def issue():

    if session.get('role') != 'student':
        return redirect('/login_page')

    student_id = session['student_id']

    book_name = request.form.get('book_name')
    author_name = request.form.get('author_name')
    book_code = request.form.get('book_code')

    from datetime import datetime, timedelta

    issue_date = datetime.now().strftime("%d-%m-%Y")
    return_date = (datetime.now() + timedelta(days=15)).strftime("%d-%m-%Y")

    # Read books
    books = []

    with open(BOOKS_FILE, "r") as f:
        books = f.readlines()

    updated_books = []
    found = False

    for line in books:

        data = line.strip().split(",")

        if len(data) == 3:

            name = data[0]
            author = data[1]
            copies = int(data[2])

            if name == book_name:

                if copies <= 0:
                    return "<script>alert('Book Not Available');window.location='/student';</script>"

                copies -= 1
                found = True

            updated_books.append(
                f"{name},{author},{copies}\n"
            )

    if found:

        with open(BOOKS_FILE, "w") as f:
            f.writelines(updated_books)

        with open(ISSUED_FILE, "a") as f:
            f.write(
                f"{student_id},{book_code},{book_name},{author_name},{issue_date},{return_date}\n"
            )

    return redirect('/student')


# ==========================
# MY BOOKS
# ==========================
@app.route('/my_books')
def my_books():

    books = []

    with open(ISSUED_FILE, "r") as f:

        for line in f:

            data = line.strip().split(",")

            if len(data) >= 6:

                if data[0] == session['student_id']:

                    books.append({
                        "code": data[1],
                        "name": data[2],
                        "author": data[3],
                        "issue_date": data[4],
                        "return_date": data[5]
                    })

    return render_template(
        "my_books.html",
        books=books
    )

# ==========================
# RETURN BOOK
# ==========================
@app.route('/return_book', methods=['POST'])
def return_book():

    if session.get('role') != 'student':
        return redirect('/login_page')

    book_code = request.form['book_code']

    issued = []

    with open(ISSUED_FILE, "r") as f:
        issued = f.readlines()

    returned_book = None

    with open(ISSUED_FILE, "w") as f:

        for line in issued:

            data = line.strip().split(",")

            if len(data) >= 6:

                student_id = data[0]
                code = data[1]

                if (
                    student_id == session['student_id']
                    and code == book_code
                ):

                    returned_book = {
                        "name": data[2],
                        "author": data[3]
                    }

                    continue

            f.write(line)

    # Increase copies in books.txt
    if returned_book:

        books = []

        with open(BOOKS_FILE, "r") as f:
            books = f.readlines()

        updated_books = []

        for line in books:

            data = line.strip().split(",")

            if len(data) == 3:

                name = data[0]
                author = data[1]
                copies = int(data[2])

                if name == returned_book["name"]:
                    copies += 1

                updated_books.append(
                    f"{name},{author},{copies}\n"
                )

        with open(BOOKS_FILE, "w") as f:
            f.writelines(updated_books)

    return redirect('/my_books')

# ==========================
# ISSUED BOOKS
# ==========================
@app.route('/issued_books')
def issued_books():

    if session.get('role') != 'admin':
        return redirect('/login_page')

    issued = []

    with open(ISSUED_FILE, "r") as f:
        issued = f.readlines()

    return render_template(
        'issued_books.html',
        issued=issued
    )


# ==========================
# LOGOUT
# ==========================
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


# ==========================
# RUN APP
# ==========================
if __name__ == '__main__':
    app.run(debug=True)