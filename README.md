# Incident OCR Extraction Project

A simple Python project for extracting structured incident data from raw OCR text.

## Structure

- `src/` - source code for OCR parsing and incident extraction
- `tests/` - unit tests
- `examples/` - example OCR text inputs
- `data/` - supporting data files or artifacts

## Getting Started

1. Create a Python virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Install package and testing extras (optional):

   ```powershell
   python -m pip install -e .[testing]
   ```

4. Run tests:

   ```powershell
   python -m pytest -q
   ```

> If VS Code shows `ModuleNotFoundError: No module named 'flask'`, make sure the Python interpreter selected by VS Code is the same one used to install dependencies.

4. Run the CLI on a sample file:

   ```powershell
   python -m src.cli examples\sample_ocr.txt
   ```

## Web Frontend and API

A simple Flask-based web frontend is available in `web/`.

- `GET /` serves the interactive OCR text input page.
- `POST /extract` accepts JSON payloads with `ocr_text` and returns structured incident data.
- `POST /upload` accepts uploaded PDF/image files and returns OCR-extracted text plus structured incident data.

Start the web app:

```powershell
python web\app.py
```

Then open `http://localhost:5000` in your browser.

### Supported upload formats

- PNG
- JPG/JPEG
- TIFF
- PDF

For PDFs, the application uses OCR on document pages. On Windows, install Poppler and make sure it is available in your PATH before uploading PDF files.

Also install Tesseract OCR separately and ensure the `tesseract` command is available in your PATH.

### API Integration Example

Send a POST request to `/extract` with a JSON body:

```json
{
  "ocr_text": "<raw OCR text>"
}
```

The response returns the same structured JSON format used by the CLI.
