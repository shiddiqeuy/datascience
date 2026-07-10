import os
import io
import zipfile
from flask import Flask, render_template, request, send_file
import pandas as pd

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 100 * 1024 * 1024
app.config["UPLOAD_FOLDER"] = os.path.join(os.path.dirname(__file__), "..", "..", "data")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/convert", methods=["POST"])
def convert():
    files = request.files.getlist("files")
    if not files or files[0].filename == "":
        return render_template("index.html", error="No files uploaded")

    zip_buffer = io.BytesIO()
    converted = []

    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            if not f.filename.lower().endswith((".xls", ".xlsx")):
                continue
            try:
                df = pd.read_excel(f)
                csv_name = os.path.splitext(f.filename)[0] + ".csv"
                csv_buffer = io.StringIO()
                df.to_csv(csv_buffer, index=False)
                zf.writestr(csv_name, csv_buffer.getvalue())
                converted.append(csv_name)
            except Exception as e:
                return render_template("index.html", error=f"Error converting {f.filename}: {str(e)}")

    if not converted:
        return render_template("index.html", error="No valid Excel files found")

    zip_buffer.seek(0)
    return send_file(
        zip_buffer,
        mimetype="application/zip",
        as_attachment=True,
        download_name="converted_csvs.zip",
    )


if __name__ == "__main__":
    app.run(debug=True)
