from flask import *
from flask import Flask

app= Flask(__name__)

@app.route('/')
def register():
    return render_template('register.html')



@app.route('/success', methods=['GET', 'POST'])
def success():
    if request.method == 'POST':
        result=request.form
        return render_template('success.html', result=result)
    else:
        return 'Getmethod' 





if __name__ == "__main__":
    app.run(debug=True)