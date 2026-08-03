from flask import Flask, render_template_string
from pathlib import Path

app = Flask(__name__, template_folder="templates")


@app.route("/")
def home():
    template_path = Path("templates/index.html")
    return render_template_string(template_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
