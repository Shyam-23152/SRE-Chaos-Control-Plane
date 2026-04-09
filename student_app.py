from flask import Flask, jsonify, send_file

app = Flask(__name__)

# Mock database for a college student
student_data = {
    "name": "Alex Mercer",
    "student_id": "CS10293",
    "course": "B.Tech Computer Science",
    "class_name": "3rd Year, Section A",
    "native_place": "Bangalore, India",
    "email": "alex.mercer@college.edu",
    "phone": "+91 9876543210",
    "semester": "Semester 6",
    "cgpa": 8.75,
    "scores": [
        {"subject": "Machine Learning", "marks": 92, "total": 100, "grade": "O"},
        {"subject": "Cloud Computing", "marks": 88, "total": 100, "grade": "A+"},
        {"subject": "Web Technologies", "marks": 95, "total": 100, "grade": "O"},
        {"subject": "Compiler Design", "marks": 84, "total": 100, "grade": "A"},
        {"subject": "Cyber Security", "marks": 89, "total": 100, "grade": "A+"}
    ]
}

@app.route('/')
def home():
    # Serves the frontend HTML file
    return send_file('student.html')

@app.route('/api/student')
def get_student_data():
    # API route to supply frontend with data
    return jsonify(student_data)

if __name__ == '__main__':
    # Running on a different port to avoid conflicts with app.py if it's running
    app.run(port=8080, debug=True)
