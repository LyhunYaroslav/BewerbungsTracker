from flask import Flask, render_template, request, redirect
from database import (
    init_db,
    add_application,
    get_applications,
    delete_application
)

app = Flask(__name__)

# Datenbank initialisieren
init_db()


# Hauptseite
@app.route("/")
def home():
    applications = get_applications()

    return render_template(
        "index.html",
        applications=applications
    )


# Neue Bewerbung hinzufügen
@app.route("/add", methods=["POST"])
def add():
    firma = request.form["firma"]
    position = request.form["position"]
    status = request.form["status"]

    add_application(firma, position, status)

    return redirect("/")


# Bewerbung löschen
@app.route("/delete/<int:id>")
def delete(id):
    delete_application(id)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)