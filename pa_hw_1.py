from flask import Flask

app = Flask(__name__)

@app.route("/")          #неверный путь
def home():
    return "Hello World!"


@app.route("/user/<name>")
def user(name):
    return f"Hello, {name}!"

if __name__ == "__main__":          #неверные кавычки
    app.run(debug=True)