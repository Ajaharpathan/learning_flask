from flask import Flask
from flask_mail import *

app = Flask(__name__)

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False

app.config['MAIL_USERNAME'] = 'azharpathan364@gmail.com'
app.config['MAIL_PASSWORD'] = 'rsaj hnce jbrv chsb'

app.config['MAIL_DEFAULT_SENDER'] = 'azharpathan364@gmail.com'

mail = Mail(app)

@app.route('/sendmail')
def sendmail():

    msg = Message(
        subject='Hello',
        recipients=['ashvinidilipingole08@gmail.com'],
    )

    msg.body='Welcome to azhar Mail'

    mail.send(msg)

    return 'Email sent successfully!'

if __name__ == '__main__':
    app.run(debug=True)