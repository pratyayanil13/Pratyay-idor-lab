from flask import Flask, render_template, request, redirect, url_for, session, abort

app = Flask(__name__)
app.secret_key = "dev-secret-key-idor"

# CTF flag placed inside Bob's invoice
FLAG_IDOR = "FLAG{classic_idor_invoice_leak}"

USERS = {
    "alice": {"password": "alice123"},
    "bob": {"password": "bob123"},
    "charlie": {"password": "charlie123"},
}

# Fake invoice database
INVOICES = {
    1: {"owner": "alice", "amount": 120.50, "description": "January subscription"},
    2: {"owner": "alice", "amount": 45.00, "description": "Add-on service"},
    3: {
        "owner": "bob",
        "amount": 999.99,
        "description": "Enterprise plan",
        "flag": FLAG_IDOR,      # 🔴 FLAG hidden in Bob's invoice
    },
    4: {"owner": "charlie", "amount": 10.00, "description": "Test invoice"},
}


@app.route("/")
def index():
    if "username" in session:
        return redirect(url_for("list_invoices"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    message = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        user = USERS.get(username)

        if not user or user["password"] != password:
            message = "Invalid username or password."
            return render_template("login.html", message=message)

        session["username"] = username
        return redirect(url_for("list_invoices"))

    return render_template("login.html", message=message)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/invoices")
def list_invoices():
    if "username" not in session:
        return redirect(url_for("login"))

    username = session["username"]

    # Show only user's own invoices
    user_invoices = [
        {"id": inv_id, **data}
        for inv_id, data in INVOICES.items()
        if data["owner"] == username
    ]

    return render_template("invoices.html", invoices=user_invoices, username=username)


@app.route("/invoice/<int:invoice_id>")
def view_invoice(invoice_id):
    if "username" not in session:
        return redirect(url_for("login"))

    invoice = INVOICES.get(invoice_id)
    if not invoice:
        abort(404)

    # 🔴 VULNERABILITY:
    # No check that invoice belongs to the logged-in user.
    return render_template("invoice.html", invoice_id=invoice_id, invoice=invoice)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
