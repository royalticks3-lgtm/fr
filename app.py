from flask import Flask, render_template, request
import random

app = Flask(__name__)

career_fortunes = [
    "You will achieve great success in your career.",
    "A new opportunity is coming soon.",
    "Hard work will bring you recognition.",
    "You may switch your career path positively.",
    "Leadership role is waiting for you."
]

general_fortunes = [
    "Happiness will enter your life soon.",
    "A surprise is waiting for you.",
    "You will meet someone important.",
    "Good news is coming.",
    "Positive changes are ahead."
]

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/result', methods=['POST'])
def result():
    name = request.form['name']
    age = request.form['age']
    dob = request.form['dob']
    choice = request.form['choice']

    if choice == "career":
        fortune = random.choice(career_fortunes)
    else:
        fortune = random.choice(general_fortunes)

    return render_template("result.html",
                           name=name,
                           age=age,
                           dob=dob,
                           fortune=fortune)

if __name__ == '__main__':
    app.run(debug=True)