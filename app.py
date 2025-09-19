from flask import Flask
import random

app = Flask(__name__)

quotes = [
    "Stay hungry, stay foolish.",
    "The best way to get started is to quit talking and begin doing.",
    "Success is not in what you have, but who you are.",
    "Dream bigger. Do bigger.",
    "Push yourself, because no one else is going to do it for you."
]

@app.route("/")
def home():
    return f"<h1>{random.choice(quotes)}</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
