from flask import Flask, request, render_template

from crm import create_crm_lead
from ai_analysis import analyze_lead
from whatsapp import send_whatsapp
from email_service import send_email

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/webhook", methods=["POST"])
def webhook():

    name = request.form.get("name")
    email = request.form.get("email")
    address = request.form.get("address")

    create_crm_lead(name, email, address)

    analysis = analyze_lead(name, email, address)

    send_whatsapp(name)

    send_email(name, email, address, analysis)

    return """
    <h2>Lead Submitted Successfully</h2>
    <p>We will contact you soon.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)