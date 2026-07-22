import csv
def gerar_id_cracha():
    return [
        {"id_cracha": "CR-101", "nome": "Carlos Silva", "setor": "TI", "data_hora": "2026-07-21 08:15:00", "ponto_acesso": "Portaria Principal", "status": "Permitido"},
        {"id_cracha": "CR-102", "nome": "Ana Souza", "setor": "Financeiro", "data_hora": "2026-07-21 08:20:00", "ponto_acesso": "Portaria Principal", "status": "Permitido"},
        {"id_cracha": "CR-103", "nome": "Marcos Lima", "setor": "Operações", "data_hora": "2026-07-21 23:45:00", "ponto_acesso": "Sala do Servidor", "status": "Permitido"},
        {"id_cracha": "CR-104", "nome": "Desconhecido", "setor": "Visitante", "data_hora": "2026-07-21 02:10:00", "ponto_acesso": "Almoxarifado", "status": "Negado"},
        {"id_cracha": "CR-104", "nome": "Desconhecido", "setor": "Visitante", "data_hora": "2026-07-21 02:11:00", "ponto_acesso": "Almoxarifado", "status": "Negado"},
        {"id_cracha": "CR-105", "nome": "Roberto Alves", "setor": "Manutenção", "data_hora": "2026-07-21 14:30:00", "ponto_acesso": "Subestação Elétrica", "status": "Permitido"},
        ]

def gerar_csv(nome_arquivo="registros.csv"):
    dados_acessos = gerar_id_cracha()
    colunas = ["id_cracha", "nome", "setor", "data_hora", "ponto_acesso", "status"]

    with open(nome_arquivo, mode="w", encoding="utf-8", newline="") as arquivo_csv:
        escritor_csv = csv.DictWriter(arquivo_csv, fieldnames=colunas)
        escritor_csv.writeheader()
        escritor_csv.writerows(dados_acessos)
    
    return nome_arquivo