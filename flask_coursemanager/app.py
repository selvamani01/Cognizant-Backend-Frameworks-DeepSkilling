from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///courses.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    code = db.Column(db.String(20))
    credits = db.Column(db.Integer)

    def __repr__(self):
        return self.name


@app.route('/')
def home():
    return "Flask Course Management API Running"


@app.route('/courses')
def get_courses():
    courses = Course.query.all()

    if not courses:
        return "No courses available"

    result = ""

    for course in courses:
        result += f"{course.name} ({course.code})<br>"

    return result


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

        if Course.query.count() == 0:
            c1 = Course(
                name="Python Programming",
                code="CS101",
                credits=4
            )

            c2 = Course(
                name="Machine Learning",
                code="AI101",
                credits=4
            )

            db.session.add(c1)
            db.session.add(c2)
            db.session.commit()

    app.run(debug=True)