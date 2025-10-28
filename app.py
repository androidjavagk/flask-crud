from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///mydb.db"

db = SQLAlchemy(app)
app.app_context().push()

class Employee(db.Model):
    empid = db.Column(db.Integer, primary_key=True) 
    name = db.Column(db.String(200), nullable=False) 
    email = db.Column(db.String(300), nullable=False) 
 

@app.route('/', methods = ['GET', 'POST'])
def home():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        emp = Employee(name=name, email=email)
        db.session.add(emp)
        db.session.commit()
    allEmp = Employee.query.all()
    count = [i+1 for i in range(len(allEmp))]
    return render_template('home.html', emp = allEmp, count=count)


@app.route('/aboutt')
def about():
    return render_template('about.html')

@app.route('/delete/<int:empid>')
def deleteEmployee(empid):
    emp = Employee.query.filter_by(empid=empid).first()
    db.session.delete(emp)
    db.session.commit()
    return redirect(url_for('home'))

@app.route('/update/<int:empid>', methods = ['GET','POST'])
def updateEmployee(empid):
    if request.method == 'POST':
        newName = request.form['newname']
        emp = Employee.query.filter_by(empid=empid).first()
        emp.name = newName
        db.session.add(emp)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('update.html', empid=empid)

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)