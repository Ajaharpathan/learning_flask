from flask import Flask, render_template
from form import Regform

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mysecretkey123'

@app.route('/', methods=['GET', 'POST'])
def register():
    frm = Regform()
    if frm.validate_on_submit():
        return render_template('success.html', frm=frm)
    return render_template('register.html', frm=frm)

if __name__ == '__main__':
    app.run(debug=True)