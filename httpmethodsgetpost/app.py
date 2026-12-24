
from flask import *

app = Flask(__name__)


# Login Form
@app.route('/')
def loginform():
    return render_template('loginform.html')


# Login Validation and Set Cookie
@app.route('/login', methods=['POST'])
def login():

    email = request.form.get('email')
    password = request.form.get('pwd')

    if email == 'azhar@gmail.com' and password == '123':

        resp = make_response(render_template('success.html'))

        resp.set_cookie('username', 'azhar')

        return resp

    else:
        return "Invalid email or password"


@app.route('/profile')
def profile():

    username = request.cookies.get('username')

    if username:
        return render_template('profile.html', name=username)

    else:
        return redirect(url_for('loginform'))


@app.route('/logout')
def logout():

    resp = make_response(redirect(url_for('loginform')))

    resp.delete_cookie('username')

    return resp


if __name__ == '__main__':
    app.run(debug=True)
