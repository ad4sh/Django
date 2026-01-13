from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Database connection
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn




# Create table
with get_db() as db:
    db.execute("""


        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL)
    """)

# READ + CREATE
@app.route("/", methods=["GET", "POST"])
def index():
    db = get_db()

    if request.method == "POST":
        name = request.form["name"]
        db.execute("INSERT INTO items (name) VALUES (?)", (name,))
        db.commit()
        return redirect(url_for("index"))

    items = db.execute("SELECT * FROM items").fetchall()
    return render_template("base.html", items=items)

# UPDATE
@app.route("/edit/<int:id>", methods=["GET","POST"])
def edit(id):
    db = get_db()
    if request.method == "POST":
        name = request.form["name"]
        db.execute("UPDATE items SET name=? WHERE id=?",(name, id))
        db.commit()
        return redirect(url_for("index"))

    item = db.execute("SELECT * FROM items WHERE id=?",(id,)).fetchone()
    return render_template("edit.html", item=item)


# DELETE
@app.route("/delete/<int:id>")
def delete(id):
    db = get_db()
    db.execute("DELETE FROM items WHERE id=?", (id,))
    db.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)

