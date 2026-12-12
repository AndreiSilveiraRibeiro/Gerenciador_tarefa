from flask import Flask, request, jsonify
import pymysql
import re
import os
import bcrypt
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

def bdd():

    return pymysql.connect(

        host = os.getenv('db_host'),
        user = os.getenv("db_user"),
        password = os.getenv("db_pass"),
        database = os.getenv("db_database")

    )

@app.route("/registrar", methods=["POST"])
def registrar():

    dados = request.get_json()

    if not isinstance(dados, dict):

        return jsonify({"erro": "dados invalidos!"}), 400

    nome = dados.get('nome')
    senha = dados.get('senha')

    if not isinstance(nome, str) or not nome: 

        return jsonify({'erro': 'falta nome!'}), 400

    nome = nome.strip()

    if not isinstance(senha, str) or not senha:

        return jsonify({'erro': 'falta senha!'}), 400

    if len(senha.encode('utf-8')) > 72:

        return jsonify({'erro': 'Senha muito longa!'}), 400

    if not re.fullmatch(r"[a-zA-ZÀ-ÿ]{3,}(?:\s+[a-zA-ZÀ-ÿ]+)+", nome):

        return jsonify({'erro': 'nome com formato errado!'}), 400

    if len(senha) <= 5:

        return jsonify({'erro': 'senha tem que conter mais de 6 caracteres!'}), 400

    conn = None

    try:

        conn = bdd()

        with conn.cursor() as cursor:

            cursor.execute("SELECT * FROM usuarios WHERE nome = %s", (nome, ))
            teste = cursor.fetchone()

            if teste:

                return jsonify({'erro': 'Já contem uma conta!'}), 409

            senha_hash = bcrypt.hashpw(senha.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

            cursor.execute("INSERT INTO usuarios(nome, senha) VALUE (%s, %s)", (nome, senha_hash))
            conn.commit()

            return jsonify({'mensagem': 'Usuario registrado com sucesso!'}), 201

    except Exception as e:

        print(e)
    
        return jsonify({'erro': 'Erro interno do servidor'}), 500
    
    finally:

        if conn:

            conn.close()

@app.route("/login", methods=['POST'])
def login():

    print('inicio')

if __name__ == "__main__":

    app.run(debug=True)