from flask import render_template, redirect, session, Blueprint, request, url_for, flash
from app.models import Usuario 

auth_pb = Blueprint("auth", __name__)

@auth_pb.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        senha = request.form.get("senha")
        
        usuario = Usuario.query.filter_by(
            email=email,
            senha=senha
        ).first()
        
        if usuario:
            session["logado"] = True
            session["usuario_id"] = usuario.id 
            session["email"] = usuario.email
            return redirect(url_for("main.home"))
        
        flash("email ou senha ínvalidos")
        
    return render_template("login.html")
    
            



@auth_pb.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))