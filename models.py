from database import db


# -----------------------------
# User Table
# -----------------------------

class User(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    fullname = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(100),
        nullable=False
    )


# -----------------------------
# Incident Table
# -----------------------------

class Incident(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    event = db.Column(
        db.String(200)
    )

    severity = db.Column(
        db.String(50)
    )

    ai_threat = db.Column(
        db.String(50)
    )

    recommendation = db.Column(
        db.Text
    )

    status = db.Column(
        db.String(50),
        default="Open"
    )