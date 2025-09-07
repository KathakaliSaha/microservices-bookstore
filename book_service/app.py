from flask import Flask, jsonify

app = Flask(__name__)

books = [
    {"id": 1, "title": "DevOps Handbook", "author": "Gene Kim"},
    {"id": 2, "title": "Kubernetes Up & Running", "author": "Kelsey Hightower"},
]

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)