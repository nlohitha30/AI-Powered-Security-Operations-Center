from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    send_file
)

from config import Config
from database import db
from models import User, Incident

import os
import pandas as pd
import matplotlib.pyplot as plt

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors


# ---------------------------------
# Flask Setup
# ---------------------------------

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)


with app.app_context():
    db.create_all()


# ---------------------------------
# Global Variables
# ---------------------------------

uploaded_data = None


dashboard_data = {
    "total": 0,
    "critical": 0,
    "high": 0,
    "medium": 0,
    "low": 0
}


# ---------------------------------
# Home
# ---------------------------------

@app.route("/")
def home():

    return redirect(url_for("login"))



# ---------------------------------
# Register
# ---------------------------------

@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]


        existing = User.query.filter_by(
            email=email
        ).first()


        if existing:

            flash(
                "Email already registered. Please login.",
                "danger"
            )

            return redirect(
                url_for("login")
            )


        user = User(
            fullname=fullname,
            email=email,
            password=password
        )


        db.session.add(user)

        db.session.commit()


        flash(
            "Registration Successful",
            "success"
        )


        return redirect(
            url_for("login")
        )


    return render_template(
        "register.html"
    )



# ---------------------------------
# Login
# ---------------------------------

@app.route("/login", methods=["GET","POST"])
def login():


    if request.method == "POST":


        email = request.form["email"]

        password = request.form["password"]



        # Demo Account

        if (
            email == "demo@soc.com"
            and password == "Demo@123"
        ):


            session["user"] = "SOC Admin"


            return redirect(
                url_for("dashboard")
            )



        # Registered User Login

        user = User.query.filter_by(

            email=email,

            password=password

        ).first()



        if user:


            session["user"] = user.fullname


            return redirect(
                url_for("dashboard")
            )



        flash(
            "Invalid Email or Password",
            "danger"
        )


    return render_template(
        "login.html"
    )



# ---------------------------------
# Logout
# ---------------------------------

@app.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("login")
    )



# ---------------------------------
# Dashboard
# ---------------------------------

@app.route("/dashboard")
def dashboard():


    if "user" not in session:

        return redirect(
            url_for("login")
        )


    incidents = Incident.query.order_by(
        Incident.id.desc()
    ).limit(5).all()



    return render_template(

        "dashboard.html",

        username=session["user"],

        total=dashboard_data["total"],

        critical=dashboard_data["critical"],

        high=dashboard_data["high"],

        medium=dashboard_data["medium"],

        low=dashboard_data["low"],

        incidents=incidents

    )



# ---------------------------------
# Upload Logs
# ---------------------------------

@app.route("/upload_logs", methods=["GET","POST"])
def upload_logs():

    global uploaded_data



    if "user" not in session:

        return redirect(
            url_for("login")
        )


    table = None



    if request.method == "POST":


        file = request.files["logfile"]


        if file:


            os.makedirs(
                "uploads",
                exist_ok=True
            )


            path = os.path.join(
                "uploads",
                file.filename
            )


            file.save(path)



            uploaded_data = pd.read_csv(path)



            dashboard_data["total"] = len(uploaded_data)



            dashboard_data["critical"] = len(
                uploaded_data[
                    uploaded_data["Severity"]=="Critical"
                ]
            )


            dashboard_data["high"] = len(
                uploaded_data[
                    uploaded_data["Severity"]=="High"
                ]
            )


            dashboard_data["medium"] = len(
                uploaded_data[
                    uploaded_data["Severity"]=="Medium"
                ]
            )


            dashboard_data["low"] = len(
                uploaded_data[
                    uploaded_data["Severity"]=="Low"
                ]
            )



            table = uploaded_data.to_html(
                classes="table table-bordered",
                index=False
            )



    return render_template(
        "upload_logs.html",
        table=table
    )



# ---------------------------------
# AI Analysis
# ---------------------------------

@app.route("/ai_analysis")
def ai_analysis():

    global uploaded_data


    if uploaded_data is None:


        flash(
            "Upload logs first",
            "warning"
        )


        return redirect(
            url_for("upload_logs")
        )



    Incident.query.delete()

    db.session.commit()



    threats=[]

    recommendations=[]



    for index,row in uploaded_data.iterrows():


        event=str(row["Event"]).lower()



        if "malware" in event:

            threat="Critical"

            recommendation="Isolate affected system immediately."


        elif "failed" in event:

            threat="High"

            recommendation="Investigate suspicious login attempts."


        elif "scan" in event:

            threat="Medium"

            recommendation="Monitor IP activity."


        else:

            threat="Low"

            recommendation="No immediate action required."



        threats.append(threat)

        recommendations.append(
            recommendation
        )



        incident=Incident(

            event=row["Event"],

            severity=row["Severity"],

            ai_threat=threat,

            recommendation=recommendation,

            status="Open"

        )


        db.session.add(incident)



    db.session.commit()



    uploaded_data["AI Threat"] = threats

    uploaded_data["Recommendation"] = recommendations



    table=uploaded_data.to_html(
        classes="table table-dark",
        index=False
    )



    return render_template(
        "ai_analysis.html",
        table=table
    )



# ---------------------------------
# Incidents
# ---------------------------------

@app.route("/incidents")
def incidents():


    data = Incident.query.all()


    return render_template(
        "incidents.html",
        incidents=data
    )



# ---------------------------------
# PDF Report
# ---------------------------------

@app.route("/download_report")
def download_report():


    filename="SOC_Report.pdf"


    doc=SimpleDocTemplate(
        filename,
        pagesize=letter
    )



    rows=[

        [
            "Event",
            "Severity",
            "Threat",
            "Status"
        ]

    ]



    incidents=Incident.query.all()



    for i in incidents:


        rows.append(

            [

                i.event,

                i.severity,

                i.ai_threat,

                i.status

            ]

        )



    table=Table(rows)



    table.setStyle(

        TableStyle([

            ("GRID",(0,0),(-1,-1),1,colors.black)

        ])

    )



    doc.build([table])


    return send_file(
        filename,
        as_attachment=True
    )



# ---------------------------------
# Run
# ---------------------------------

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )