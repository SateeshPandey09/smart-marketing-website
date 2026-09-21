from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=BASE_DIR
)

app.secret_key = "smart-marketing-secret"


@app.route("/")
def home():
    return render_template("newfile.html")


@app.route("/contact", methods=["POST"])
def contact():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please fill all fields.")
        return redirect(url_for("home") + "#contact")

    message_file = os.path.join(BASE_DIR, "messages.txt")

    with open(message_file, "a", encoding="utf-8") as f:
        f.write(
            f"Time: {datetime.now()}\n"
            f"Name: {name}\n"
            f"Email: {email}\n"
            f"Message: {message}\n"
            f"{'-' * 50}\n"
        )

    flash("Thank you! Your message has been received.")

    return redirect(url_for("home") + "#contact")


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )