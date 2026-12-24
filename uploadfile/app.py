from flask import *
app=Flask(__name__)

@app.route('/')
def upload():
    return render_template('uploadfile.html')


@app.route('/success', methods=['POST'])
def success():
    if request.method == 'POST':
        f=request.files['file1']
        f.save(f.filename)
        return render_template('success.html', name='file')


if __name__=='__main__':
    app.run(debug=True)