from flask import *
import sqlite3

app = Flask(__name__)


@app.route('/insert')
def add():
    nm = 'Tom'
    sl = 10

    with sqlite3.connect('employee.db') as con:
        cur = con.cursor()
        s = "INSERT INTO Employee(name, salary) VALUES (?, ?)"
        cur.execute(s, (nm, sl))
        con.commit()

    return 'inserted successfully'


if __name__ == '__main__':
    app.run(debug=True)