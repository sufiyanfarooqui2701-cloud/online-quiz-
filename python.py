from flask import Flask, render_template, request

app = Flask(__name__)

# Questions Data
quiz = [
    {
        "question": "Which language is used for web apps?",
        "options": ["Python", "Java", "HTML", "All of the above"],
        "answer": "All of the above"
    },
    {
        "question": "Which is not a programming language?",
        "options": ["Python", "HTML", "Java", "C++"],
        "answer": "HTML"
    },
    {
        "question": "Which company developed Python?",
        "options": ["Google", "Microsoft", "Guido van Rossum", "IBM"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "None"],
        "answer": "Central Processing Unit"
    }
]

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/quiz')
def quiz_page():
    return render_template("quiz.html", quiz=quiz)

@app.route('/result', methods=['POST'])
def result():
    score = 0

    for i in range(len(quiz)):
        selected = request.form.get(f"q{i}")
        if selected == quiz[i]["answer"]:
            score += 1

    return render_template("result.html", score=score, total=len(quiz))

if __name__ == "__main__":
    app.run(debug=True)