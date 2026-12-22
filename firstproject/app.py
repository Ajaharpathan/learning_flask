from flask import Flask
app = Flask(__name__)

# @app.route('/home')
def home():
    return "good Afternoon"


@app.route('/about')
def about():
    return 'This is about page'

@app.route('/contact/<name>')
def contact(name):
    return 'This is contact page'+ name

@app.route('/details/<age>')
def details(age):
    return f"welcome{age}"

@app.route('/gallery')
def gallery():
    return 'This is gallery page'


app.add_url_rule('/home', view_func=home)


if __name__ == '__main__':
    app.run(debug=True)