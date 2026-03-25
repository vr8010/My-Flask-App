from flask import *
from database import create_table, insert_user, get_user, get_all_users

app = Flask(__name__)

# Create DB table (runs once when app starts)
create_table()


# ✅ HOME PAGE
@app.route('/')
def home():
    return render_template('home.html')


# ✅ REGISTRATION (with name, email, domain, password)
@app.route('/registration', methods=['GET', 'POST'])
def registration():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        domain = request.form['domain']
        password = request.form['password']

        insert_user(name, email, domain, password)
        return redirect('/login')

    return render_template('registration.html')


# ✅ LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = get_user(email, password)

        if user:
            return f"Login Successful. Welcome {user['name']}!"
        else:
            return "Invalid Email or Password"

    return render_template('login.html')


# ✅ REGISTRATION DATA
@app.route('/registrationdata')
def registrationdata():
    users = get_all_users()
    return render_template('registrationdata.html', users=users)


if __name__ == '__main__':
    app.run(debug=True, port=2222)