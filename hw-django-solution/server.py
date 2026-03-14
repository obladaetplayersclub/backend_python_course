from flask import Flask, jsonify, request
from dotenv import dotenv_values

from controllers import operation

app = Flask(__name__)


def _config() -> dict[str, str]:
    return {k: v for k, v in dotenv_values(".env").items() if v is not None}


def get_port() -> int:
    value = _config().get("PORT")
    if value is None:
        return 5000
    try:
        return int(value)
    except ValueError:
        return 5000


def get_debug() -> bool:
    value = _config().get("DEBUG")
    if value is None:
        return True
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


@app.route("/")
def server_info() -> str:
    return "My server"


@app.route("/author")
def author():
    author_data = {
        "name": "Konstantin",
        "course": 2,
        "age": 20,
    }
    return jsonify(author_data)


@app.route("/sum")
def runner():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    return jsonify({"sum": operation(a, b)})


if __name__ == "__main__":
    app.run(debug=get_debug(), port=get_port())
