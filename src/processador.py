import csv
import sqlite3
from datetime import datetime

def criar_alerta(data_hora_str, status):
    data_hora = datetime.strptime(data_hora_str, "%Y-%m-%d %H:%M:%S")
    hora = data_hora.hour

    # o CSV traz "Negado"; lower() evita falhar por causa de maiúsculas
    if status.strip().lower() == "negado":
        return "CRITICO"
    elif hora >= 22 or hora < 6:
        return "SUSPEITO"
    else:
        return "NORMAL"

def processar_salvar(csv_path="registros.csv", db_path="seguranca.db"):
    conexao = sqlite3.connect(db_path)
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS registros_acesso (
        id integer primary key autoincrement,
        id_cracha text,
        nome text,
        setor text,
        data_hora text,
        ponto_acesso text,
        status text,
        nivel_alerta text
        )
    """)
    # limpa a carga anterior para não duplicar registros ao rodar de novo
    cursor.execute("DELETE FROM registros_acesso")

    with open(csv_path, mode="r", encoding="utf-8") as arquivo:
        leitor_csv = csv.DictReader(arquivo)
        for linha in leitor_csv:
            alerta = criar_alerta(linha["data_hora"], linha["status"])

            cursor.execute("""
                INSERT INTO registros_acesso (id_cracha, nome, setor, data_hora, ponto_acesso, status, nivel_alerta)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                linha["id_cracha"],
                linha["nome"],
                linha["setor"],
                linha["data_hora"],
                linha["ponto_acesso"],
                linha["status"],
                alerta))

    conexao.commit()
    conexao.close()

    return db_path
