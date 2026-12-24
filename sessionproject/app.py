from flask import *
app=Flask(__name__)
app.secret_key="abc"




@app.route('/home')
def setsession():
    # resp=make_response("<h1>setting session</h1>")
    resp=make_response("<a href='/getvalue'>GetValue</a>")

    session['fname']="Mysession"
    return resp


@app.route('/getvalue')
def getsession():
    s=session.get('fname')
    return s



if __name__ == '__main__':
    app.run(debug=True)