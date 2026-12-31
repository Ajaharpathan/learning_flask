from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, SubmitField, SelectField, RadioField
from wtforms.validators import DataRequired

class Regform(FlaskForm):
    name = StringField('Name', validators=[DataRequired(message='Please enter your name')])
    gender = RadioField('Gender', choices=[('M', 'Male'), ('F', 'Female')])
    address = TextAreaField('Address')
    email = StringField('Email', validators=[DataRequired(message='Please enter your email')])
    age = IntegerField('Age', validators=[DataRequired(message='Please enter your age')])
    course = SelectField('Programming Languages', choices=[('py', 'Python'), ('jv', 'Java'), ('DA', 'Data Analytics')])
    submit = SubmitField('Submit')