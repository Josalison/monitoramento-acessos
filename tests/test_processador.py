import sqlite3

import pytest

from src.gerador import gerar_csv
from src.processador import criar_alerta, processar_salvar


@pytest.mark.parametrize("data_hora, status, esperado", [
    ("2026-07-21 14:30:00", "Permitido", "NORMAL"),
    ("2026-07-21 23:45:00", "Permitido", "SUSPEITO"),
    ("2026-07-21 05:59:00", "Permitido", "SUSPEITO"),
    ("2026-07-21 06:00:00", "Permitido", "NORMAL"),
    ("2026-07-21 14:30:00", "Negado", "CRITICO"),
])
def test_nivel_de_alerta(data_hora, status, esperado):
    assert criar_alerta(data_hora, status) == esperado


def test_rodar_duas_vezes_nao_duplica(tmp_path):
    csv, banco = str(tmp_path / "r.csv"), str(tmp_path / "s.db")
    gerar_csv(csv)
    processar_salvar(csv, banco)
    processar_salvar(csv, banco)
    conn = sqlite3.connect(banco)
    niveis = dict(conn.execute("SELECT nivel_alerta, COUNT(*) FROM registros_acesso GROUP BY 1"))
    conn.close()
    assert niveis == {"NORMAL": 3, "SUSPEITO": 1, "CRITICO": 2}
