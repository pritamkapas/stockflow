# Product Registration & Barcode Generator

A beginner-friendly Flask + SQLite project. It registers products, generates Code 128 barcodes, previews them, downloads/prints barcode images, and manages inventory.

## 1. Requirements
- Python 3.10 or newer
- Internet connection for installing packages

## 2. Open the project
Extract the ZIP, open the `product_barcode_project` folder in VS Code, then open Terminal.

## 3. Install packages
```bash
python -m pip install -r requirements.txt
```

## 4. Run
```bash
python app.py
```
Open this address in your browser:
http://127.0.0.1:5000

## 5. Test
Add a product such as:
- Product Name: Wireless Mouse
- SKU: WM-001
- Category: Electronics
- Price: 29.99

Click **Generate Barcode**. The product will be saved in SQLite and its Code 128 barcode will appear in the preview and inventory.

## Project structure
- `app.py` — Flask routes, database operations and barcode generation
- `inventory.db` — created automatically when the app runs
- `templates/dashboard.html` — dashboard UI
- `templates/product.html` — product details page
- `static/css/style.css` — responsive styling
- `static/barcodes/` — generated barcode PNG files

## Notes
- Each SKU must be unique.
- The weather/news/recipe APIs shown in the other AI Agent project are not part of this barcode project.
- This is a local learning/demo application. Change `app.secret_key` before deploying publicly.
