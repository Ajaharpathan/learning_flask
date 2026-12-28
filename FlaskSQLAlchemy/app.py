
from flask import *
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

app.secret_key = "abc"

db = SQLAlchemy(app)


class Department(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    dname = db.Column(db.String(50), nullable=False)

    def __init__(self, id, dname):
        self.id = id
        self.dname = dname


with app.app_context():
    db.create_all()


# DISPLAY
@app.route('/list')
def listdept():

    dept = Department.query.all()

    return render_template('listdept.html', dept=dept)


# INSERT
@app.route('/insert', methods=['GET', 'POST'])
def insert():

    if request.method == 'POST':

        iid = request.form.get('text1')
        dnm = request.form.get('text2')

        if not iid or not iid.isdigit() or not dnm:
            return "Please enter a valid ID and department name."

        iid = int(iid)

        dept = Department(id=iid, dname=dnm)

        db.session.add(dept)
        db.session.commit()

        return redirect('/list')

    return render_template('insert.html')


# UPDATE
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):

    dept = db.get_or_404(Department, id)

    if request.method == 'POST':

        dnm = request.form.get('dname')

        if not dnm:
            return "Department name is required."

        dept.dname = dnm

        db.session.commit()

        return redirect('/list')

    return render_template('update.html', dept=dept)


# DELETE
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):

    dept = db.get_or_404(Department, id)

    db.session.delete(dept)
    db.session.commit()

    return redirect('/list')


if __name__ == '__main__':
    app.run(debug=True)
