
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def hello_world():
    students = [
        {'name': 'abc', 'age': 20, 'subject': 'cs'},
        {'name': 'xyz', 'age': 22, 'subject': 'aiml'},
        {'name': 'uvw', 'age': 25, 'subject': 'ds'}
    ]
    return render_template("index.html", students=students)

@app.route('/about')
def about():
    gaga = {
        'name': 'bob',
        'age': 20,
        'usn': 12345,
        'city': 'db pura',
        'skills': 'coder'
    }
    return render_template("about.html", gaga=gaga)

@app.route('/contact')
def contact():
    sufi = {
        'name': 'sufi',
        'age': 20,
        'usn': 12345,
        'city': 'db pura',
        'skills': 'coder'
    }
    return render_template("contact.html", sufi=sufi)

@app.route('/services')
def services():
    gagana = {
        'name': 'gagana',
        'age': 20,
        'usn': 12345,
        'city': 'db pura'
    }
    return render_template("services.html", gagana=gagana)

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
