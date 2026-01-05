# Recommeded by : chrome extension[jsonview]

from flask import Flask, render_template, jsonify, request, abort

app = Flask(__name__)

# In-memory database (temporary)
books = [
    {"id": 1, "title": "Book 1", "author": "Author 1"},
    {"id": 2, "title": "Book 2", "author": "Author 2"},
    {"id": 3, "title": "Book 3", "author": "Author 3"},
]


def get_next_id():
    return max(book["id"] for book in books) + 1 if books else 1


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


# -------------------- READ ALL --------------------
@app.route("/books", methods=["GET"])
def get_books():
    return jsonify({"count": len(books), "data": books}), 200


# -------------------- READ ONE --------------------
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        abort(404, description="Book not found")
    return jsonify(book), 200


# -------------------- CREATE --------------------
@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json()

    if not data:
        abort(400, description="Invalid JSON")

    title = data.get("title")
    author = data.get("author")

    if not title or not author:
        abort(400, description="Title and author are required")

    new_book = {"id": get_next_id(), "title": title, "author": author}

    books.append(new_book)
    return jsonify(new_book), 201


# -------------------- DELETE --------------------
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)

    if not book:
        abort(404, description="Book not found")

    books.remove(book)
    return jsonify({"message": "Book deleted successfully"}), 200


# -------------------- ERROR HANDLERS --------------------
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": error.description}), 404


@app.errorhandler(400)
def bad_request(error):
    return jsonify({"error": error.description}), 400


if __name__ == "__main__":
    app.run(debug=True)
