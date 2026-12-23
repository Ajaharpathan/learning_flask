from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def loginform():
    return render_template('loginform.html')



@app.route('/login', methods=['GET'])
def login():
    username=request.args.get('uname')
    password=request.args.get('pwd')
    if username == 'azhar' and password == '123':
        return 'welcome'+username

    else:
        return 'page is not found'
# @app.route('/login', methods=['POST'])
# def login():
#     username = request.form['uname']
#     password = request.form['pwd']

#     if username == 'azhar' and password == '123':
#         return 'Welcome ' + username
#     else:
#         return 'Invalid username or password'

if __name__ == '__main__':
    app.run(debug=True)