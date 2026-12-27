from flask import Flask

app = Flask(__name__)

@app.route("/hello")
def hello():
    return "Привет с сервера!"

# Без этих двух строк сервер не запустится!
if __name__ == "__main__":
    app.run(debug=True)
