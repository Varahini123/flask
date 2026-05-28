from flask import Flask, render_template, request, redirect, url_for

from atm import HDFC_ATM

from otp_module import generate_otp

app = Flask(__name__)

atm = HDFC_ATM()

generated_otp = ""

# =========================
# REGISTER PAGE
# =========================
@app.route("/")
def register_page():

    return render_template("register.html")


# =========================
# REGISTER
# =========================
@app.route("/register", methods=["POST"])
def register():

    username = request.form["username"]

    gmail = request.form["gmail"]

    pin = request.form["pin"]

    balance = request.form["balance"]

    if balance == "":

        balance = 0

    balance = int(balance)

    message = atm.register(
        username,
        gmail,
        pin,
        balance
    )

    if message == "Registration Successful":

        return redirect(url_for("login_page"))

    return render_template(
        "register.html",
        message=message
    )


# =========================
# LOGIN PAGE
# =========================
@app.route("/loginpage")
def login_page():

    return render_template("login.html")


# =========================
# LOGIN
# =========================
@app.route("/login", methods=["POST"])
def login():

    global generated_otp

    gmail = request.form["gmail"]

    pin = request.form["pin"]

    if atm.login(gmail, pin):

        generated_otp = generate_otp()

        return render_template(
            "otp.html",
            otp=generated_otp
        )

    return "Invalid Gmail or PIN"


# =========================
# VERIFY OTP
# =========================
@app.route("/verify_otp", methods=["POST"])
def verify_otp():

    entered_otp = request.form["otp"]

    if entered_otp == str(generated_otp):

        return redirect(url_for("dashboard"))

    return "Invalid OTP"


# =========================
# DASHBOARD
# =========================
@app.route("/dashboard")
def dashboard():

    return render_template(
        "home.html",
        username=atm.username,
        balance=atm.check_balance()
    )


# =========================
# DEPOSIT
# =========================
@app.route("/deposit", methods=["POST"])
def deposit():

    amount = int(request.form["amount"])

    atm.deposit(amount)

    return redirect(url_for("dashboard"))


# =========================
# WITHDRAW
# =========================
@app.route("/withdraw", methods=["POST"])
def withdraw():

    amount = int(request.form["amount"])

    if atm.withdraw(amount):

        return redirect(url_for("dashboard"))

    return "Insufficient Balance"


# =========================
# CHANGE PIN
# =========================
@app.route("/change_pin", methods=["POST"])
def change_pin():

    old_pin = request.form["old_pin"]

    new_pin = request.form["new_pin"]

    if atm.change_pin(old_pin, new_pin):

        return redirect(url_for("dashboard"))

    return "Wrong Old PIN"


# =========================
# LOGOUT
# =========================
@app.route("/logout")
def logout():

    return redirect(url_for("login_page"))


# =========================
# RUN FLASK
# =========================
if __name__ == "__main__":

    app.run(debug=True)