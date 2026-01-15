from flask import render_template, redirect, url_for, Blueprint, request
from app.models import Usuario
from app import db

user_pb = Blueprint("user", __name__)

@user_pb.route("/adc_user", methods=["POST", "GET"])
def adc_user():
    if request.method == "POST":
        new = Usuario(
           email = request.form.get("email"),
           senha = request.form.get("senha") 
        )
        
        db.session.add(new)
        db.session.commit()
        return redirect(url_for("auth.login"))
        
    return render_template("usuario.html")
        