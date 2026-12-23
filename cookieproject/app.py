from flask import *
app = Flask(__name__)


@app.route('/setcookie')
def cookie():
    # resp = make_response('<h1>this is set </h1>')
    resp = make_response(render_template('setcookie.html'))
    resp.set_cookie('fname', 'azhar')
    return resp


@app.route('/getcookie')
def getcookie():
    name=request.cookies.get('fname')
    return f"cookies value:{name}"



if __name__ == '__main__':
    app.run(debug=True)