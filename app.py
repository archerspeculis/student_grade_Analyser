# app.py
from flask import Flask, render_template, request
from student import Student

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    usn = request.form["usn"]

    marks_input = request.form["marks"]
    marks = list(map(float, marks_input.split(",")))

    student = Student(name, usn, marks)

    return render_template(
        "result.html",
        name=student.name,
        usn=student.usn,
        marks=student.marks,
        average=round(student.average, 2),
        grade=student.grade
    )


if __name__ == "__main__":
    app.run(debug=True)