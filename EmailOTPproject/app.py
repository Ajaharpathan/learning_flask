import random
from flask import Flask, render_template, request, redirect, url_for, session
from flask_mail import Mail, Message

app = Flask(__name__)
app.secret_key = 'FlaskMail@2026_Azhar'

# Gmail SMTP Configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False

app.config['MAIL_USERNAME'] = 'azharpathan364@gmail.com'
app.config['MAIL_PASSWORD'] = 'mzul cpet dsbd frlx'  
app.config['MAIL_DEFAULT_SENDER'] = app.config['MAIL_USERNAME']

mail = Mail(app)


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user_email = request.form.get('email')
        otp = str(random.randint(100000, 999999))
        session['otp'] = otp
        session['email'] = user_email

        try:
            msg = Message(
                subject='Email Verification OTP',
                recipients=[user_email]
            )
            msg.body = f'Your OTP for email verification is: {otp}'
            mail.send(msg)
            return redirect(url_for('verify'))
        except Exception as e:
            print("SMTP Error:", repr(e))
            return render_template('index.html', message='Email sending failed.', color='red')

    return render_template('index.html')


@app.route('/verify', methods=['GET', 'POST'])
def verify():
    if 'otp' not in session:
        return redirect(url_for('index'))

    if request.method == 'POST':
        entered_otp = request.form.get('otp')
        if entered_otp == session.get('otp'):
            session.pop('otp', None)
            return render_template('verify.html', verified=True)
        else:
            return render_template('verify.html', message='Invalid OTP. Try again.', color='red')

    return render_template('verify.html')


if __name__ == '__main__':
    app.run(debug=True)