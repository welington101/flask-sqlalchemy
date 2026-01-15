from flask import render_template, jsonify, Blueprint
import requests

main_pb = Blueprint("main", __name__)

@main_pb.route("/")
def home():
    return render_template("home.html")

@main_pb.route("/index")
def index():
    return render_template("index.html")

@main_pb.route("/dolar")
def dolar():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
    dados = requests.get(url).json()
    return jsonify(dados)
