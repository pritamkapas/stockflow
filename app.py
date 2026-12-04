from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory, abort
import sqlite3
from pathlib import Path
from datetime import datetime
import re
import barcode
from barcode.writer import ImageWriter

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "inventory.db"
BARCODE_DIR = BASE_DIR / "static" / "barcodes"
BARCODE_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL,
                sku TEXT NOT NULL UNIQUE,
                category TEXT NOT NULL,
                price REAL NOT NULL,
                barcode_file TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        conn.commit()

def make_barcode(sku):
    # Keep the filename safe while preserving the SKU stored in the database.
    safe_sku = re.sub(r"[^A-Za-z0-9_-]", "_", sku)
    filename = f"{safe_sku}"
    code = barcode.get("code128", sku, writer=ImageWriter())
    saved_path = code.save(str(BARCODE_DIR / filename))
    return Path(saved_path).name

@app.route("/")
def index():
    with get_db() as conn:
        products = conn.execute(
            "SELECT * FROM products ORDER BY id DESC"
        ).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    return render_template(
        "dashboard.html",
        products=products,
        total=total,
        generated=total,
        recent=products[:5]
    )

@app.route("/generate", methods=["POST"])
def generate():
    product_name = request.form.get("product_name", "").strip()
    sku = request.form.get("sku", "").strip()
    category = request.form.get("category", "").strip()
    price_text = request.form.get("price", "").strip()

    if not all([product_name, sku, category, price_text]):
        flash("Please fill in all product details.", "error")
        return redirect(url_for("index"))

    try:
        price = float(price_text)
        if price < 0:
            raise ValueError
    except ValueError:
        flash("Enter a valid price (zero or greater).", "error")
        return redirect(url_for("index"))

    try:
        barcode_file = make_barcode(sku)
        with get_db() as conn:
            conn.execute("""
                INSERT INTO products
                (product_name, sku, category, price, barcode_file, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                product_name, sku, category, price, barcode_file,
                datetime.now().strftime("%d %b %Y, %I:%M %p")
            ))
            conn.commit()
    except sqlite3.IntegrityError:
        flash("That SKU already exists. Please use a unique SKU.", "error")
        return redirect(url_for("index"))
    except Exception as exc:
        flash(f"Could not generate barcode: {exc}", "error")
        return redirect(url_for("index"))

    flash(f"Barcode generated for {product_name}.", "success")
    return redirect(url_for("index", selected=sku))

@app.route("/product/<int:product_id>")
def view_product(product_id):
    with get_db() as conn:
        product = conn.execute(
            "SELECT * FROM products WHERE id = ?", (product_id,)
        ).fetchone()
    if product is None:
        abort(404)
    return render_template("product.html", product=product)

@app.route("/delete/<int:product_id>", methods=["POST"])
def delete_product(product_id):
    with get_db() as conn:
        product = conn.execute(
            "SELECT * FROM products WHERE id = ?", (product_id,)
        ).fetchone()
        if product is None:
            abort(404)
        conn.execute("DELETE FROM products WHERE id = ?", (product_id,))
        conn.commit()

    barcode_path = BARCODE_DIR / product["barcode_file"]
    if barcode_path.exists():
        barcode_path.unlink()
    flash(f"{product['product_name']} was deleted.", "success")
    return redirect(url_for("index"))

@app.route("/barcode/<path:filename>")
def download_barcode(filename):
    return send_from_directory(BARCODE_DIR, filename, as_attachment=True)

@app.route("/health")
def health():
    return {"status": "ok", "message": "Product Barcode Generator is running"}

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
