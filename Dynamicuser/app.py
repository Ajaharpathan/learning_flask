from flask import *
app = Flask(__name__)

@app.route('/table/<int:num>')
def table(num):
   return render_template('table.html', n=num)




@app.route('/admin/<uname>/uage>')
def admin(uname, uage):
    return render_template('admin.html')


@app.route('/staff')
def staff():
    return render_template('staff.html')



@app.route('/employee')
def employee():
    return render_template('employee.html')

@app.route('/user/<name>')
def user(name):
    if name == 'admin':
        return redirect(url_for('admin'))
    if name == 'staff':
        return redirect(url_for('staff'))
    if name == 'employee':
        return redirect(url_for('employee'))



    
    

if __name__ == '__main__':
    app.run(debug=True)