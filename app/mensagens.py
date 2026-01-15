from flask import render_template, redirect, url_for, request, Blueprint, session
from app.models import Mensagem
from app import db

mensagens_pb = Blueprint("mensagens", __name__)

@mensagens_pb.route("/mensagens")
def listar_mensagens():
    if not session.get("logado"):
        return redirect(url_for("auth.login"))
    
    mensagens = Mensagem.query.all()
    
    return render_template("mensagens.html", mensagens=mensagens)


@mensagens_pb.route("/mensagem/nova", methods=["POST", "GET"])
def nova_mensagem():
    
    if request.method == "POST":
        msg = Mensagem(
        nome = request.form.get("nome"),
        email = request.form.get("email"),
        mensagem = request.form.get("mensagem"))
    
        db.session.add(msg)
        db.session.commit()
        
        return redirect(url_for("mensagens.listar_mensagens"))
    
    return render_template("nova_mensagem.html")
        
        
@mensagens_pb.route("/mensagem/<int:id>/editar", methods=["POST", "GET"])
def editar_mensagem(id):
    msg = Mensagem.query.get_or_404(id)
    
    if request.method == "POST":
        msg.email = request.form.get("email")
        msg.nome = request.form.get("nome")
        msg.mensagem = request.form.get("mensagem")
        
        db.session.commit()
        return redirect(url_for("mensagens.listar_mensagens"))
    
    return render_template("editar.html", mensagem=msg)

@mensagens_pb.route("/mensagem/<int:id>/excluir")
def excluir(id):
    msg = Mensagem.query.get_or_404(id)
    
    db.session.delete(msg)
    db.session.commit()
    
    return redirect(url_for("mensagens.listar_mensagens"))
    
    