from dotenv import dotenv_values
from flask import Flask, jsonify, request

from .controllers import operation

app = Flask(__name__)


@app.route("/")
def server_info():
    return "My server"


@app.route("/author")
def author():
    author = {
        "name": "German Shubin",
        "course": 2,
        "age": 19,
    }
    return jsonify(author)


def get_port() -> int:
    port = dotenv_values(".env").get("PORT", None)
    if port is not None:
        return int(port)
    return 5000

def get_mode() -> bool:
    debug = dotenv_values(".env").get("DEBUG", None)
    if debug is None:
        return True
    return debug.strip().lower() == "true"


@app.route("/sum")
def runner():
    a = request.args.get('a', type=int)
    b = request.args.get('b', type=int)
    return jsonify({'sum': operation(a, b)})


if __name__ == "__main__":
    app.run(debug=get_mode(), port=get_port())
