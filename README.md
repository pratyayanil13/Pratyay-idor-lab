🧾 IDOR Lab — Insecure Direct Object Reference (CTF-Style)
Overview

This lab demonstrates a classic IDOR vulnerability, where authenticated users can access other users' resources simply by modifying a numerical ID in the URL.

One of the invoices contains a CTF flag, which should NOT be accessible to unauthorized users.

💡 Learning Objectives

Understand object-level authorization flaws

Identify IDOR vulnerabilities in REST-style routes

Access unauthorized data by manipulating URL parameters

Extract sensitive information (flag) from another user’s invoice

Learn how to implement proper access control

🏗️ Tech Stack

Python 3

Flask 3

HTML templates

📦 Installation & Setup
1. Install dependencies
pip install -r requirements.txt

2. Run the lab
python3 app.py


Visit the app:

http://127.0.0.1:5000

🧾 Scenario

A simple invoice viewer allows authenticated users to:

Log in

View only their own invoices (intended)

But… invoice pages can be accessed at /invoice/<id>

There is no authorization check, so users can access ANY invoice by changing the number.

🔎 Vulnerability
IDOR — Direct Object Access Without Verification

The view function:

@app.route("/invoice/<int:invoice_id>")
def view_invoice(invoice_id):
    invoice = INVOICES.get(invoice_id)
    return render_template("invoice.html", invoice=invoice)


Missing:

if invoice["owner"] != session["username"]:
    abort(403)

🎯 Challenge Goal

Log in as a normal user (alice) and retrieve the flag hidden in Bob’s invoice (#3).

Flag:

FLAG{classic_idor_invoice_leak}

🛠️ Exploitation Steps

Log in as:

Username: alice
Password: alice123


View your invoices → you only see:

Invoice #1

Invoice #2

Now manually open:

http://127.0.0.1:5000/invoice/3


This is Bob's invoice — unauthorized access

Notice the flag printed:

FLAG{classic_idor_invoice_leak}


This confirms successful exploitation.

🧯 Remediation

Implement object-level authorization:

if invoice["owner"] != session["username"]:
    abort(403)


Never expose sequential numeric IDs

Use UUIDs instead

Implement centralized access control logic

Perform RBAC or ABAC verification

📌 Note

This application is intentionally vulnerable and meant only for learning.
