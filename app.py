from flask import Flask, render_template, request, redirect, url_for
from models import db, Book, Reader, Loan

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///library.db"
db.init_app(app)

@app.route("/")
def index():
    books = Book.query.all()
    return render_template("index.html", books=books)

@app.route("/search")
def search():
    query = request.args.get("q", "")
    books = Book.query.filter(Book.title.ilike(f"%{query}%")).all()
    return render_template("index.html", books=books, query=query)

@app.route("/book/<int:book_id>")
def book_detail(book_id):
    book = Book.query.get_or_404(book_id)
    return render_template("book.html", book=book)

@app.route("/loan/<int:book_id>", methods=["POST"])
def loan_book(book_id):
    book = Book.query.get_or_404(book_id)
    if book.available:
        book.available = False
        db.session.commit()
    return redirect(url_for("book_detail", book_id=book_id))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)