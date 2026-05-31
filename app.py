from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import joblib
import requests

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///patients.db'

db = SQLAlchemy(app)

model = joblib.load('model.pkl')


class Patient(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    fullname = db.Column(db.String(100))
    dob = db.Column(db.String(100))
    email = db.Column(db.String(100))

    glucose = db.Column(db.Integer)
    haemoglobin = db.Column(db.Integer)
    cholesterol = db.Column(db.Integer)

    remarks = db.Column(db.String(200))


@app.route('/', methods=['GET', 'POST'])
def home():

    result = ""

    if request.method == 'POST':

        fullname = request.form['fullname']
        dob = request.form['dob']
        email = request.form['email']

        glucose = int(request.form['glucose'])
        haemoglobin = int(request.form['haemoglobin'])
        cholesterol = int(request.form['cholesterol'])

        # ML Prediction

        prediction = model.predict([
            [glucose, haemoglobin, cholesterol]
        ])

        result = prediction[0]

        # External API Call

        response = requests.get(
            "https://api.github.com"
        )

        api_status = response.status_code

        result = result + " | API Connected"

        # Save Data

        patient = Patient(
            fullname=fullname,
            dob=dob,
            email=email,
            glucose=glucose,
            haemoglobin=haemoglobin,
            cholesterol=cholesterol,
            remarks=result
        )

        db.session.add(patient)

        db.session.commit()

    patients = Patient.query.all()

    return render_template(
        "index.html",
        result=result,
        patients=patients
    )


@app.route('/delete/<int:id>')
def delete(id):

    patient = Patient.query.get(id)

    db.session.delete(patient)

    db.session.commit()

    return redirect('/')


@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):

    patient = Patient.query.get(id)

    if request.method == 'POST':

        patient.fullname = request.form['fullname']

        patient.email = request.form['email']

        db.session.commit()

        return redirect('/')

    return render_template(
        'update.html',
        patient=patient
    )


if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)