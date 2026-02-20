import json
import subprocess
import os
import uuid
import getpass
import hmac
import hashlib
from datetime import datetime

# ============== configs ==================
chave = b"sua_chave" 
GERAR_ID = str(uuid.uuid4())
ADMIN_USER = getpass.getuser()

log_file = "logs/auditoria.json"

if not os.path.exists("logs"):
    os.makedirs("logs")


def gerar_assinatura(mensagem):
    return hmac.new(
        chave,
        mensagem.encode(),
        hashlib.sha256
    ).hexdigest()

def registrar_log(nivel, mensagem):
    horario = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    registro = {
        "data": horario,
        "execution_id": GERAR_ID,
        "admin_user": ADMIN_USER,
        "nivel": nivel,
        "mensagem": mensagem

    }
    assinatura = gerar_assinatura(json.dumps(registro))
    registro["assinatura"] = assinatura

    with open(log_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(registro) + "\n")


def usuario_existe(username):
    resultado = subprocess.run(
        ["net", "user", username],
        capture_output=True,
        text=True
    )
    return resultado.returncode == 0

def criar_usuario(nome, passwd, group):
    try:
        if usuario_existe(nome):
            registrar_log("Aviso", f"Usuario {nome} já existe.") 
            return
        subprocess.run(
            ["net", "user", nome, passwd, "/add"],
            check =True
        )
        subprocess.run(
            ["net", "localgroup", group, nome, "/add"],
            check=True
        )
        registrar_log("info", f"Usuario {nome} criado no grupo {group}.")  

    except subprocess.CalledProcessError as e:
        registrar_log("ERROR", f"Erro ao criar {nome}: {e}")



def main():

    registrar_log("INFO", "Inicio da execução...")      

    with open("usuarios.json", "r", encoding="utf-8") as file:
        usuarios = json.load(file)

    for user in usuarios:
        criar_usuario(
            user["nome"],
            user["passwd"],
            user["group"]
        )    

    registrar_log("INFO", "FIM DA EXECUÇÃO")    

if __name__ == "__main__":
    main()