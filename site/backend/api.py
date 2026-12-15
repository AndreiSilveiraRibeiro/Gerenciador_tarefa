from flask import Flask, request, jsonify
import pymysql
import re
import os
import bcrypt
from flask_cors import CORS
import secrets
import hashlib
from email.message import EmailMessage
import smtplib

app = Flask(__name__)

CORS(app)

def bdd():

    return pymysql.connect(

        host = os.getenv('db_host'),
        user = os.getenv("db_user"),
        password = os.getenv("db_pass"),
        database = os.getenv("db_database")

    )

def enviar_email(destinatario, token):

    email = EmailMessage()

    email['Subject'] = 'Recuperação de senha'
    email['From'] = os.getenv('EMAIL_USER')
    email['To'] = destinatario

    link = f"http://localhost:5500/esquecisenha?token={token}"

    email.set_content(f"""
Olá!

Recebemos uma solicitação para redefinir sua senha.

Acesse o link abaixo para criar uma nova senha:

{link}

O link expira em 30 minutos.

Se você não solicitou essa alteração, ignore este e-mail.
""")

    with smtplib.SMTP('smtp.gmail.com', 587) as smtp:

        smtp.starttls()

        smtp.login(
            os.getenv('EMAIL_USER'),
            os.getenv('EMAIL_PASSWORD')
        )

        smtp.send_message(email)

@app.route("/registrar", methods=["POST"])
def registrar():

    dados = request.get_json()

    if not isinstance(dados, dict):

        return jsonify({"erro": "dados invalidos!"}), 400

    nome = dados.get('nome')
    senha = dados.get('senha')
    email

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

            cursor.execute("INSERT INTO usuarios(nome, senha, email) VALUE (%s, %s)", (nome.upper(), senha_hash, email))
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

    dados = request.get_json()

    if not isinstance(dados, dict) or not dados:

        return jsonify({'erro': 'Sem dados enviado!'}), 400

    nome = dados.get('nome')
    senha = dados.get('senha')

    if not isinstance(nome, str) or not nome.strip():

        return jsonify({'erro': 'Faltou nome!'}), 400

    if not isinstance(senha, str) or not senha:

        return jsonify({'erro': 'faltou senha!'}), 400

    conn = None

    try:

        conn = bdd()

        with conn.cursor() as cursor:

            cursor.execute("SELECT nome, senha FROM usuarios WHERE nome = %s", (nome, ))
            resultado = cursor.fetchone()

            if not resultado:

                return jsonify({'erro': 'Nome ou senha!'}), 401

            senhab = resultado[1]

            if not bcrypt.checkpw(senha.encode('utf-8'), senhab.encode("utf-8")):

                return jsonify({'erro': 'Nome ou senha!'}), 401

            return jsonify({'msg': 'Usuario autenticado com sucesso!'}), 200
            
 
    except Exception as e:

        print(e)

        return jsonify({'erro': 'Erro interno do servidor'}), 500

    finally:

        if conn:

            conn.close()

@app.route("/esquecisenha", methods=['POST'])
def esqueci():

    dados = request.get_json()

    if not isinstance(dados, dict) or not dados:

        return jsonify({'erro': 'Falta de envio de dados!'}), 400

    nome = dados.get('nome')
    senha = dados.get('senha')

    if not isinstance(nome, str) or not nome.strip():

        return jsonify({'erro': 'Nome Invalido!'}), 400

    if not isinstance(senha, str) or not senha:

        return jsonify({'erro': 'Senha Invalido!'}), 400

    conn = None

    try:

        conn = bdd()

        with conn.cursor() as cursor:

            cursor.execute("SELECT * FROM usuarios WHERE nome = %s", (nome, ))
            if not cursor.fetchone():

                return jsonify({'erro': 'Usuario nao encontrado!'}), 401

    except Exception as e:

        print(e)

        return jsonify({'erro': 'Erro interno no servidor!'}), 500

    finally:

        if conn:

            conn.close()

@app.route("/recuperar", methods=['POST'])
def recuperar():

    dados = request.get_json()

    if not isinstance(dados, dict) or not dados:

        return jsonify({'erro': 'Nenhum dado enviado!'}), 400

    email = dados.get("email")

    if not isinstance(email, str) or not email or not re.fullmatch(r"^[a-zA-Z0-9._%+-]+@[a-z]{2,}\.com$", email):

        return jsonify({'erro': 'formato de email invalido!'}), 401

    token = secrets.token_urlsafe(32)

    token_hash = hashlib.sha256(token.encode('utf-8')).hexdigest()

    conn = None

    try:

        conn = bdd()

        with conn.cursor() as cursor:

            cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email))

            if not cursor.fetchone():

                return jsonify({'msg': 'Se tiver o email cadastrado sera enviado um email!'}), 200

            cursor.execute("UPDATE usuarios SET token = %s, data_expira = DATE_ADD(NOW(), INTERVAL 30 minute) WHERE email = %s", (token_hash, email))

            conn.commit()

            enviar_email(email, token)

            return jsonify({'msg': 'Se tiver o email cadastrado sera enviado um email!'}), 200

    except Exception as e:

        print(e)

        return jsonify({'erro': 'Erro interno no servidor!'}), 500

    finally:

        if conn:

            conn.close()

if __name__ == "__main__":

    app.run(debug=True)